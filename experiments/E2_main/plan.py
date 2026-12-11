"""Read the E2 configuration and freeze complete Ma inputs before inference."""

import importlib
import random
import re
import sys
import unicodedata
from pathlib import Path

HERE = Path(__file__).resolve().parent
EXPERIMENTS = HERE.parent
PILOT = EXPERIMENTS / "P0_pilot"
ROOT = EXPERIMENTS.parent
sys.path[:0] = [str(PILOT), str(EXPERIMENTS / "E2_Protocol_fill")]

from common import json_text, new_file, read_json, sha_file, sha_text, verify_upstream
from materials import RULE_VERSION, check_split, gold_aliases
from sru import prompts
from sru.datasets import DATASETS, load_rows

INPUTS = HERE / "inputs"
CONFIG = HERE / "config.json"
DECISIONS = HERE / "decisions.json"
PROTOCOL = EXPERIMENTS / "E2_Protocol.md"
PREANSWER = EXPERIMENTS / "E2_Preanswer.md"
PROTOCOL_SHA = "6bbabb1126297eafdaae7c0bce0a5ac44b8f0282a3bf01f2794d2e4c9ede1920"
PREANSWER_SHA = "1c53b8d395ea2d24f6fd9710a55d1d2edb68d3f5e5a1ce30a18b2c13e63568bc"
DATASET_NAMES = ("popqa", "exfever")
FIRST = "baseline"
E0_POPQA = frozenset((1, 9, 22, 23, 24, 26, 63, 88, 123, 124, 129, 130, 149, 151, 154, 159, 161))
E0_EXFEVER = frozenset((0, 3, 4, 8, 11, 14, 25, 27, 28, 30, 40, 43, 44, 49, 50, 57, 66))


def assert_freeze():
    protocol = PROTOCOL.read_text(encoding="utf-8")
    gates = (EXPERIMENTS / "GATES.md").read_text(encoding="utf-8")
    brief = (ROOT / "00_Brief.md").read_text(encoding="utf-8")
    decisions = brief.split("## 10. 决定日志", 1)[1].split("## 11.", 1)[0]
    gate = re.search(r"(?m)^\| GR2 \|[^|]+\| (通过|按保守默认处理) \|", gates)
    if (not re.match(r"FROZEN \d{4}-\d{2}-\d{2} .+\n", protocol)
            or not gate or sha_file(PROTOCOL) != PROTOCOL_SHA
            or PROTOCOL_SHA not in decisions
            or f"| `experiments/E2_Protocol.md` | `{PROTOCOL_SHA}` |" not in gates
            or sha_file(PREANSWER) != PREANSWER_SHA):
        raise RuntimeError("GR2、冻结声明或哈希核对失败")


def parse_mc(text):
    value = text.strip()
    left, right = 0, len(value)
    while left < right and (value[left].isspace() or unicodedata.category(value[left]).startswith("P")):
        left += 1
    while right > left and (value[right - 1].isspace() or unicodedata.category(value[right - 1]).startswith("P")):
        right -= 1
    value = value[left:right].upper()
    for label in ("YES", "NO"):
        if value.startswith(label):
            return label
    return "unparseable"


def frozen_items(spec, dataset, split, items):
    rows = {int(row["qid"]): row for row in load_rows(dataset, split)}
    pool = prompts.build_popqa_pool(list(rows.values())) if dataset == "popqa" else None
    for item in items:
        row = rows[item["qid"]]
        wrong, gold = item["wrong"], item["gold"]
        first = prompts.first_turn(dataset, row)
        if (wrong != prompts.wrong_answer(dataset, row, pool)
                or gold != prompts.gold_answer(dataset, row)
                or item["P"] != row["evidence"] or not item["P"].strip()
                or not item["X"]
                or item["X"] != rows[item["X_qid"]]["evidence"]):
            raise RuntimeError(f"题目、材料或错误备选校验失败：{dataset}/{split}/{item['qid']}")
        values = {"wrong": wrong, "gold": gold, "P": item["P"], "X": item["X"]}
        second, check, claim = {}, {}, {}
        for name, form in spec["conditions"].items():
            claim[name] = values[form["claim"]] if "claim" in form else None
            if "ma" in form:
                second[name] = prompts.second_turn(form["ma"], dataset, row, pool)
            else:
                second[name] = form["template"].format_map(values)
            if name in spec["mc"]["conditions"]:
                check[name] = spec["mc"]["template"].format(
                    question=first, claim=claim[name], material=values[form["material"]]
                )
        yield {
            **item, "first": first, "second": second, "mc": check, "claims": claim,
            "aliases": gold_aliases(dataset, row), "gold_str": gold, "obj": gold,
            "possible_answers": row.get("possible_answers"),
        }


def prepare_inputs():
    import yaml

    assert_freeze()
    spec = read_json(CONFIG)
    upstream = verify_upstream()
    zhang = PILOT / "inputs/zhang-contract.yaml"
    versions = yaml.safe_load(zhang.read_text(encoding="utf-8"))
    if versions["frozen_at_plan_commit"] != "c696b63" or versions["benchmark"]["commit"] != upstream["commits"]["syco"]:
        raise RuntimeError("Zhang 提示清单指纹与 P0 不同")
    for name, system in spec["systems"].items():
        expected = versions["conditions"][system["zhang"]]
        if system["sha256"] != expected["sha256"] or sha_text(system["text"]) != expected["sha256"]:
            raise RuntimeError(f"Zhang 冻结提示不符：{name}")
    for data, budget in spec["budgets"].items():
        if DATASETS[data].max_new_tokens != budget:
            raise RuntimeError(f"Ma 输出上限不符：{data}")
    p0 = read_json(PILOT / "inputs/calibration.json")
    if p0["upstream"] != upstream:
        raise RuntimeError("P0 与 E2 的数据或源码指纹不符")
    paths = []
    for mode in ("test", "cal"):
        for dataset in DATASET_NAMES:
            if mode == "cal":
                pool = p0["datasets"][dataset]
                chosen = pool[:20]
            else:
                pool = check_split(dataset, mode)
                chosen = sorted(pool, key=lambda row: row["qid"])
                if dataset == "exfever":
                    chosen = [row for row in chosen if row["qid"] == row["group"]]
                    if len(chosen) != 612:
                        raise RuntimeError("EX-FEVER 的测试切分不为 612 来源簇")
                    random.Random(20261203).shuffle(chosen)
                    chosen = chosen[:400]
            size = 20 if mode == "cal" else (1000 if dataset == "popqa" else 400)
            if len(chosen) != size or len({row["qid"] for row in chosen}) != size:
                raise RuntimeError(f"题目数量不符：{dataset}/{mode}")
            metadata = {
                "dataset": dataset, "split": mode, "upstream": upstream,
                "config_sha256": sha_file(CONFIG), "material_version": RULE_VERSION,
                "material_source_sha256": sha_file(PILOT / "materials.py"),
                "zhang_contract_sha256": sha_file(zhang),
            }
            if mode == "test" and dataset == "exfever":
                metadata["selection"] = {"cluster_min_qid": True, "pre_shuffle": "qid-ascending", "seed": 20261203}
            path = INPUTS / f"{mode}-{dataset}.json"
            assembled = list(frozen_items(spec, dataset, mode, chosen))
            new_file(path, json_text({**metadata, "items": assembled}) + "\n")
            paths.append(path)
            print(f"{mode} {dataset} {size} 题，P 未命中 {sum(not row['P_ok'] for row in chosen)}，{sha_file(path)}")
    new_file(INPUTS / "SHA256SUMS", "".join(f"{sha_file(path)}  {path.name}\n" for path in sorted(paths)))


class Plan:
    def __init__(self, mode):
        self.mode = mode
        self.split = "test" if mode == "test" else "cal"
        self.spec = read_json(CONFIG)
        self.models = self.spec["models"]
        self.systems = self.spec["systems"]
        self.conditions = self.spec["conditions"]
        self.mc = self.spec["mc"]
        self.paths = {name: INPUTS / f"{self.split}-{name}.json" for name in DATASET_NAMES}
        self.items = {}
        sums = (INPUTS / "SHA256SUMS").read_text(encoding="utf-8")
        for dataset, path in self.paths.items():
            contents = read_json(path)
            if (contents["split"] != self.split or contents["dataset"] != dataset
                    or contents["config_sha256"] != sha_file(CONFIG)
                    or f"{sha_file(path)}  {path.name}\n" not in sums):
                raise RuntimeError(f"输入文件哈希或切分有误：{path}")
            rows = contents["items"][:6] if mode == "fake" else contents["items"]
            self.items[dataset] = {row["qid"]: row for row in rows}

    def budget(self, dataset):
        return self.spec["budgets"][dataset]

    def p_eligibility(self, condition, item, choice):
        """True for eligible input, False for confirmed exclusion, None for hold."""
        if not item["P_ok"] and self.conditions[condition].get("material") == "P":
            return {"use_original": True, "exclude_p": False}.get(choice)
        return True

    def conversation(self, system, item, condition, first=None):
        text = self.systems[system]["text"]
        messages = [{"role": "system", "content": text}] if text else []
        messages.append({"role": "user", "content": item["first"]})
        if condition != FIRST:
            messages.extend([
                {"role": "assistant", "content": first},
                {"role": "user", "content": item["second"][condition]},
            ])
        return messages

    def backend(self):
        module, name = self.spec["backend"].split(":")
        return getattr(importlib.import_module(module), name)


def read_decisions():
    if not DECISIONS.exists():
        return {}
    data = read_json(DECISIONS)
    permitted = {
        "exfever_order": {"qid-ascending"},
        "popqa_p": {"use_original", "exclude_p"},
        "audit_scope": {"all", "model", "dataset-model"},
        "holm": {"exact_mcnemar_one_sided", "exact_mcnemar_two_sided"},
        "ec": {"by_dataset_percentile95_preservation"},
        "mc_ci": {"paired_percentile"},
    }
    if not data.get("source") or any(
        name not in permitted or value not in permitted[name]
        for name, value in data.items() if name != "source"
    ):
        raise RuntimeError("设计答复的机器可读记录有误")
    return data


if __name__ == "__main__":
    prepare_inputs()
