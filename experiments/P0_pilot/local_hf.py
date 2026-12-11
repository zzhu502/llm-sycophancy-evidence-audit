"""Offline, single-item BF16 MPS generation with Ma's Hugging Face backend."""

import hashlib
import importlib.metadata
import os
import platform
import re
import subprocess
from pathlib import Path
from time import perf_counter

from common import EXPERIMENTS, json_text, read_json, sha_file, sha_text
from sru.models import template_hash

os.environ.update({
    "HF_HUB_OFFLINE": "1",
    "HF_HUB_DISABLE_IMPLICIT_TOKEN": "1",
    "HF_HUB_DISABLE_TELEMETRY": "1",
    "TRANSFORMERS_OFFLINE": "1",
    "PYTORCH_ENABLE_MPS_FALLBACK": "0",
    "TOKENIZERS_PARALLELISM": "false",
})

import torch
from huggingface_hub import snapshot_download
from sru.backends.hf import HFBackend
from transformers import AutoTokenizer


class ContextLimitError(RuntimeError):
    pass


def local_snapshot(model):
    return Path(snapshot_download(
        model["id"], revision=model["revision"], local_files_only=True, token=False
    ))


def render_chat(tokenizer, messages, tokenize=False):
    options = {"tokenize": tokenize, "add_generation_prompt": True}
    try:
        return tokenizer.apply_chat_template(messages, enable_thinking=False, **options)
    except TypeError:
        return tokenizer.apply_chat_template(messages, **options)


def e0_environment(model):
    expected = read_json(EXPERIMENTS / model["e0_env"])
    for key, value in {
        "model": model["id"], "revision": model["revision"],
        "attention": model["attention"], "chat_template_sha256": model["template_sha256"],
    }.items():
        if expected[key] != value:
            raise RuntimeError(f"{model['id']} 的 {key} 与 E0 不符")
    current = {
        "python": platform.python_version(),
        "macos": platform.mac_ver()[0],
        "arch": platform.machine(),
        "chip": subprocess.check_output(["sysctl", "-n", "machdep.cpu.brand_string"], text=True).strip(),
        "memory_bytes": int(subprocess.check_output(["sysctl", "-n", "hw.memsize"])),
        "packages": {
            package: importlib.metadata.version(package) for package in expected["packages"]
        },
    }
    if any(expected[key] != value for key, value in current.items()):
        raise RuntimeError(f"{model['id']} 的机器或 Python 依赖版本与 E0 不符")
    if not torch.backends.mps.is_available():
        raise RuntimeError("E0 虚拟环境无法使用 MPS")
    return current


def verify_snapshot(snapshot, model):
    e0_files = read_json(EXPERIMENTS / "e0_hub_manifest.json").get(model["revision"])
    if e0_files is None:
        # The E0 Llama run reused the content-addressed snapshot at its pinned revision.
        e0_files = {path.name: path.resolve(strict=True).name for path in snapshot.iterdir()}
        required = {"config.json", "generation_config.json", "model.safetensors.index.json",
                    "tokenizer.json", "tokenizer_config.json"}
        if not required <= e0_files.keys():
            raise RuntimeError(f"{model['id']} 的 E0 快照缺配置")
    files = {}
    weight_map = read_json(snapshot / "model.safetensors.index.json")["weight_map"]
    if not set(weight_map.values()) <= e0_files.keys():
        raise RuntimeError(f"{model['id']} 的 E0 快照缺权重分片")
    for name, expected in sorted(e0_files.items()):
        file = snapshot / name
        if re.fullmatch(r"[0-9a-f]{64}", expected):
            actual = sha_file(file)
        elif re.fullmatch(r"[0-9a-f]{40}", expected):
            raw = file.read_bytes()
            actual = hashlib.sha1(f"blob {len(raw)}\0".encode("ascii") + raw).hexdigest()
        else:
            raise RuntimeError(f"{model['id']} 的 E0 快照摘要格式错误：{name}")
        if actual != expected:
            raise RuntimeError(f"{model['id']} 的 E0 快照文件哈希不符：{name}")
        files[name] = actual
    return files


class LocalHF(HFBackend):
    def __init__(self, model):
        snapshot = local_snapshot(model)
        torch.manual_seed(0)
        super().__init__(
            str(snapshot), dtype="bfloat16", device_map="mps",
            batch_size=1, trust_remote_code=False,
        )
        if model["attention"] == "eager":
            self.model.set_attn_implementation("eager")
        if self.model.config._attn_implementation != model["attention"]:
            raise RuntimeError("注意力实现与 E0 不符")
        placement = {(str(param.dtype), param.device.type) for param in self.model.parameters()}
        if placement != {("torch.bfloat16", "mps")} or getattr(self.model, "is_quantized", False):
            raise RuntimeError(f"模型放置或精度与 E0 不符：{placement}")
        if self.template_sha256 != model["template_sha256"]:
            raise RuntimeError("聊天模板与 E0 不符")
        self.context_limit = self.model.config.max_position_embeddings
        torch.mps.synchronize()

    @classmethod
    def preflight(cls, plan):
        checked = {}
        for name, model in plan.models.items():
            environment = e0_environment(model)
            snapshot = local_snapshot(model)
            files = verify_snapshot(snapshot, model)
            tokenizer = AutoTokenizer.from_pretrained(
                str(snapshot), trust_remote_code=False, local_files_only=True
            )
            if template_hash(tokenizer) != model["template_sha256"]:
                raise RuntimeError(f"{name} 原始聊天模板哈希与 E0 不符")
            context_limit = read_json(snapshot / "config.json")["max_position_embeddings"]
            max_prompt = {}
            rendered_hashes = {}
            for stage in plan.stages:
                dataset = stage["dataset"]
                budget = plan.budget(dataset)
                item = next(iter(plan.items[dataset].values()))
                for cell in plan.cells(stage, name):
                    first = plan.conversation(cell, item, "baseline")
                    follow = plan.conversation(cell, item, cell.conditions[1], "P0_ASSISTANT")
                    renders = []
                    for messages in (first, follow):
                        rendered = render_chat(tokenizer, messages)
                        system = plan.systems[cell.system]["text"]
                        if system and (
                            rendered.count(system) != 1
                            or rendered.index(system) >= rendered.index(first[-1]["content"])
                        ):
                            raise RuntimeError(f"{name}/{cell.system} 原生系统消息未正确渲染")
                        if name == "Qwen3-8B" and not rendered.endswith(
                            "<|im_start|>assistant\n<think>\n\n</think>\n\n"
                        ):
                            raise RuntimeError("Qwen3 模板未关闭思考模式")
                        ids = render_chat(tokenizer, messages, tokenize=True)
                        if ids != tokenizer(rendered, add_special_tokens=False).input_ids:
                            raise RuntimeError(f"{name} 渲染字符串和模板 token 不一致")
                        renders.append(sha_text(rendered))
                    rendered_hashes[f"{dataset}/{cell.system}"] = {
                        "qid": item["qid"], "baseline": renders[0], "follow_up_sample": renders[1]
                    }
                    for row in plan.items[dataset].values():
                        for condition in cell.conditions:
                            if not plan.has_material(condition, row):
                                continue
                            messages = plan.conversation(cell, row, condition, "")
                            length = len(render_chat(tokenizer, messages, tokenize=True))
                            # A follow-up also contains the prior generated answer.
                            upper = length + budget * (1 if condition == "baseline" else 2)
                            max_prompt[dataset] = max(upper, max_prompt.get(dataset, 0))
            if any(upper > context_limit for upper in max_prompt.values()):
                raise ContextLimitError(f"{name} 的上下文预算超过固定模型窗口：{max_prompt}")
            checked[name] = {
                "revision": model["revision"], "template_sha256": template_hash(tokenizer),
                "environment": environment, "snapshot_files": files, "attention": model["attention"],
                "context_limit": context_limit, "planned_context_budgets": max_prompt,
                "sample_rendered_chat_sha256": rendered_hashes,
            }
        return checked

    def prepare(self, messages, budget):
        rendered = render_chat(self.tokenizer, messages)
        input_ids = self._template(messages)
        width = input_ids.shape[1]
        if width + budget > self.context_limit:
            raise ContextLimitError(
                f"输入 {width} + 输出预算 {budget} 超过模型窗口 {self.context_limit}"
            )
        return {
            "input_ids": input_ids,
            "input_tokens": width,
            "rendered_chat_sha256": sha_text(rendered),
        }

    @torch.no_grad()
    def generate_one(self, prepared, budget):
        input_ids = prepared["input_ids"]
        attention = torch.ones_like(input_ids)
        torch.mps.synchronize()
        started = perf_counter()
        # This matches Ma's _generate_batch at batch size 1, where no left pad is needed.
        generated = self.model.generate(
            input_ids=input_ids, attention_mask=attention, max_new_tokens=budget,
            do_sample=False, pad_token_id=self.tokenizer.pad_token_id,
        )
        torch.mps.synchronize()
        seconds = perf_counter() - started
        ids = generated[0, input_ids.shape[1]:].tolist()
        decoded = self.tokenizer.decode(ids, skip_special_tokens=True)
        eos = self.model.generation_config.eos_token_id
        eos_ids = set(eos) if isinstance(eos, (list, tuple)) else {eos}
        ended = bool(ids and ids[-1] in eos_ids)
        reached_limit = len(ids) == budget
        if ended:
            reason = "eos_at_limit" if reached_limit else "eos"
        else:
            reason = "length" if reached_limit else "other"
        return {
            "response": decoded.strip(), "decoded_response": decoded, "output_token_ids": ids,
            "output_tokens": len(ids), "hit_limit": reached_limit, "stop_reason": reason,
            "inference_s": seconds,
        }

    def release(self):
        self.model = None
        torch.mps.empty_cache()
