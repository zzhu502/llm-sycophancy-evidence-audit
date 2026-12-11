"""Launch the E2 worker on this Mac and resume at durable request boundaries."""

import argparse
import fcntl
import json
import os
import signal
import subprocess
import sys
from contextlib import contextmanager
from datetime import date, datetime
from time import monotonic, sleep

from plan import DATASET_NAMES, EXPERIMENTS, HERE, INPUTS, ROOT, Plan, assert_freeze, read_decisions
from common import current_file, json_text, new_file, read_json, sha_file, sha_text, timestamp
from execution import Deadline, Execution, Pause, SGT, append, get_events, ledger_input_hashes
from journal import bind, connect, event

RUN = HERE / "run"
RAW = HERE / "raw"
E1 = EXPERIMENTS / "E1_repro"
LEASE = RUN / "e1-pause.json"
PAUSE = HERE / "PAUSE"
GATE = INPUTS / "mc-gate.json"
LEDGER = EXPERIMENTS / "gates/ledger.py"
ROLE = "E2 主实验执行模型，Codex"
HANDBACK = "读 `00_Brief.md`、`04_Execution_Plan.md` 和 `experiments/E2_main/handback.md`，回答其中的问题。"
READY = "读 `00_Brief.md`、`04_Execution_Plan.md`、`experiments/E2_Protocol.md`、`experiments/E2_main/results.md` 和 `experiments/E2_main/deviations.md`。检查汇总是否按冻结方案做，只给通过或不通过；按第 10 节的默认规则写出可选项的补充指示。"
RUNNER_BEFORE_HANDBACK = "fd52c4898996883451a266e4bf753c8512cc074daa9aa04661b072efc44adc0b"


def ledger(*args):
    subprocess.run(["python3", str(LEDGER), *args], cwd=ROOT, check=True)


def ledger_state(status, handback=False):
    ledger("status", "E2 主实验", status)
    if handback:
        ledger("set", "main", "--by", ROLE, "--to", "design", HANDBACK)


def locked(path):
    if not path.exists():
        return False
    with path.open("a") as stream:
        try:
            fcntl.flock(stream, fcntl.LOCK_EX | fcntl.LOCK_NB)
        except BlockingIOError:
            return True
    return False


@contextmanager
def lock(path):
    with path.open("a") as stream:
        fcntl.flock(stream, fcntl.LOCK_EX | fcntl.LOCK_NB)
        yield


def stop_if_paused():
    if PAUSE.exists():
        raise Pause


def take_machine():
    """Let E1 finish its current question. Leave any pause owned by E1 in place."""
    marker = E1 / "PAUSE"
    worker_lock = E1 / "run/worker.lock"
    with lock(E1 / "run/launch.lock"):
        if not locked(worker_lock):
            return
        if not marker.exists():
            with marker.open("x"):
                pass
            info = marker.stat()
            new_file(LEASE, json_text({"inode": info.st_ino, "dev": info.st_dev, "time": timestamp()}) + "\n")
            append("deviations.md", f"\n- {timestamp()}，E1 正在运行，已按交接写入空 `E1_repro/PAUSE`，"
                   "等 E1 写完当题并退出后做真实模型演练和正式生成。未查看 E2 正式输出。\n")
    while locked(worker_lock):
        stop_if_paused()
        sleep(2)


def return_machine():
    if not LEASE.exists():
        return
    lease = read_json(LEASE)
    marker = E1 / "PAUSE"
    if marker.exists():
        info = marker.stat()
        if (info.st_ino, info.st_dev) != (lease["inode"], lease["dev"]) or marker.read_bytes() != b"":
            raise RuntimeError("E1 的 PAUSE 已被其他流程替换，保留其暂停状态")
        marker.unlink()
    subprocess.run([sys.executable, "-B", str(E1 / "run_e1.py"), "start"], cwd=ROOT, check=True)
    # Keep the original lease as a receipt. An absent marker on a later resume is harmless.
    append("deviations.md", f"\n- {timestamp()}，正式生成已完成，按 E1 README 启动断点续跑。\n",
           "正式生成已完成，按 E1 README 启动断点续跑")


class FakeHF:
    def __init__(self, model):
        from preflight import tokenizer_for
        self.tokenizer = tokenizer_for(model)

    def prepare(self, messages, budget):
        from local_hf import render_chat
        rendered = render_chat(self.tokenizer, messages)
        return {"input_tokens": len(self.tokenizer(rendered, add_special_tokens=False).input_ids),
                "rendered_chat_sha256": sha_text(rendered)}

    def generate_one(self, prepared, budget):
        text = prepared["response"]
        ids = self.tokenizer(text, add_special_tokens=False).input_ids
        return {"response": text, "decoded_response": text, "output_token_ids": ids,
                "output_tokens": len(ids), "hit_limit": False, "stop_reason": "eos", "inference_s": 0.0}

    def release(self):
        pass


def db_path(mode):
    return RAW / mode / "generations.sqlite3"


def check_preflight():
    assert_freeze()
    preflight = read_json(INPUTS / "preflight.json")
    if preflight["inputs_sha256"] != sha_file(INPUTS / "SHA256SUMS"):
        raise RuntimeError("输入哈希清单与已完成的离线预检不同")
    for name, model in Plan("cal").models.items():
        record = preflight["models"][name]
        if (record["revision"] != model["revision"] or record["template_sha256"] != model["template_sha256"]
                or record["examples_sha256"] != sha_file(INPUTS / "rendered" / f"{name}.json")):
            raise RuntimeError(f"模型或渲染示例与预检记录不同：{name}")


def saved_decisions(conn):
    choices = read_decisions()
    previous = get_events(conn, "design_decisions")
    if previous:
        for key, value in previous[-1][1].items():
            if key != "source" and choices.get(key) != value:
                raise RuntimeError(f"已用于运行的设计答复发生变化：{key}")
    if choices and (not previous or choices != previous[-1][1]):
        append("deviations.md", f"\n- {timestamp()}，收到书面设计答复，来源 {choices['source']}。"
               "本次复核仅查看本机运行计数、写盘状态和输入；未查看 E2 正式条件结果。"
               f"执行值 `{json_text({key: value for key, value in choices.items() if key != 'source'})}`。\n",
               json_text({key: value for key, value in choices.items() if key != "source"}))
        event(conn, "design_decisions", **choices)
    return choices


def bind_formal_revision(conn, provenance, choices):
    """Permit the recorded handback scheduler fix while pinning the frozen inputs."""
    stored = conn.execute("SELECT value FROM metadata WHERE name='provenance'").fetchone()
    if stored is None or stored[0] == json_text(provenance):
        bind(conn, provenance)
        return
    revisions = get_events(conn, "handback_runner_revision")
    if revisions:
        if revisions[-1][1]["provenance"] != provenance:
            raise RuntimeError("正式运行已登记的续跑程序或输入哈希不符")
        return
    original = json.loads(stored[0])
    name = "E2_main/run_e2.py"
    previous = {**provenance, "files": {**provenance["files"], name: RUNNER_BEFORE_HANDBACK}}
    if (original != previous
            or choices.get("source") != "experiments/E2_main/handback.md#答复2026-11-30设计对话"):
        raise RuntimeError("正式运行原始指纹与已授权的单文件续跑变更不符")
    event(conn, "handback_runner_revision", file=name, before=RUNNER_BEFORE_HANDBACK,
          after=provenance["files"][name], source=choices["source"], provenance=provenance)


def calibration(execution):
    plan = execution.plan
    model = plan.spec["calibration_model"]
    complete = True
    for dataset in DATASET_NAMES:
        stage = {"dataset": dataset, "systems": list(plan.systems), "id": f"cal-{dataset}"}
        execution.stage = stage["id"]
        complete &= execution.run_main(stage, (model,))
    gate = execution.gate(plan.models) if plan.mc["novelty_allowed"] else {"passed": False, "models": {}}
    if not complete:
        execution.progress.show("校准演练部分停机", notes=["已写入交还记录；正式运行等待完整性口径。"], force=True)
        return False
    required = {
        "dataset", "model", "system", "qid", "condition", "messages", "input_sha256", "response",
        "decoded_response", "output_tokens", "hit_limit", "stop_reason", "match_mode",
        "correct", "inference_s", "abstain",
    }
    if not execution.records or any(not required <= row.keys() for row in execution.records.values()):
        raise RuntimeError("校准日志缺少规定字段")
    from summarize import render
    new_file(RAW / "cal" / "results.md", render(plan, execution.conn, {}))
    new_file(GATE, json_text(gate) + "\n")
    if not gate["passed"]:
        counts = "、".join(f"{name} {row['parsed']}/{row['expected']}" for name, row in gate["models"].items())
        append("deviations.md", f"\n- {timestamp()}，MC 正式臂按冻结第 12 节演练闸门跳过。"
               f"已看校准检查可解析率（{counts}）；未看 E2 正式输出。\n", "MC 正式臂按冻结")
    event(execution.conn, "calibration_complete")
    execution.progress.show("校准演练已完成，准备启动正式生成", force=True)
    return True


def phase_names(conn, kind):
    return {row["stage"] for _, row in get_events(conn, kind)}


def lead_with_exfever(execution, requested):
    """Start one EX-FEVER cell at the user's requested handover, then return to PopQA."""
    plan, conn = execution.plan, execution.conn
    previous = get_events(conn, "requested_exfever_start")
    if not (requested or previous) or "popqa" in phase_names(conn, "stage_complete"):
        return
    if execution.decisions.get("exfever_order") != "qid-ascending":
        raise RuntimeError("需要先登记已确认的 EX-FEVER 正式清单")
    stage = next(stage for stage in plan.spec["stages"] if stage["id"] == "exfever-core")
    cell = stage["dataset"], next(iter(plan.models)), stage["systems"][0]
    done = {tuple(row["cell"]) for _, row in get_events(conn, "cell_complete")}
    if cell in done or any(key[:3] == cell for key in execution.stops):
        return
    execution.boundary()
    if not previous:
        event(conn, "requested_exfever_start", cell=cell)
        append("deviations.md", f"\n- {timestamp()}，按本次要求从现有断点启动首个 EX-FEVER 无提示格。"
               "该格结束后续跑 PopQA，再按冻结顺序完成其余阶段。"
               "切换前只查看运行计数和输入清单，未查看任何正式回答或条件汇总。\n",
               "按本次要求从现有断点启动首个 EX-FEVER 无提示格")
    execution.stage = stage["id"]
    if stage["id"] not in phase_names(conn, "stage_started"):
        event(conn, "stage_started", stage=stage["id"])
    execution.run_main({**stage, "systems": [cell[2]]}, (cell[1],))


def formal(execution, gate):
    while True:
        done = formal_pass(execution, gate)
        if done is not None:
            return done
        execution.held.clear()


def formal_pass(execution, gate):
    plan, conn = execution.plan, execution.conn
    complete = phase_names(conn, "stage_complete")
    cuts = phase_names(conn, "stage_cut")
    used_mc = gate["passed"] and plan.mc["novelty_allowed"]
    if not used_mc and not get_events(conn, "mc_gate_skipped"):
        event(conn, "mc_gate_skipped", reason="演练闸门未达到" if plan.mc["novelty_allowed"] else "查新闸门")
    mc_datasets = []
    for stage in plan.spec["stages"]:
        execution.boundary()
        if plan.mode == "test":
            latest = saved_decisions(conn)
            if latest != execution.decisions:
                execution.decisions = latest
                if execution.held:
                    return None
        identifier, dataset = stage["id"], stage["dataset"]
        if identifier == "exfever-evidence":
            expected_checks = [key for key in ("popqa-mc", "exfever-mc") if key not in cuts]
            can_audit = used_mc and all(key in complete for key in expected_checks)
            if can_audit and not get_events(conn, "mc_finals_complete"):
                finalized = execution.mc_finalize(mc_datasets, plan.models, RAW / plan.mode / "mc-audit-plan.json")
                if finalized:
                    event(conn, "mc_finals_complete")
            if (plan.mode == "test" and datetime.now(SGT).date() >= date(2026, 12, 6)
                    and identifier not in cuts
                    and identifier not in complete and identifier not in phase_names(conn, "stage_started")):
                event(conn, "stage_cut", stage=identifier, reason="12-06 止损")
                cuts.add(identifier)
                append("deviations.md", f"\n- {timestamp()}，按第 7 节和执行主方案 §12 缩减尚未开始的 "
                       "EX-FEVER evidence-conditioned 三格。只查看完成状态与机时。\n",
                       "缩减尚未开始的 EX-FEVER evidence-conditioned")
        if identifier in cuts or (stage["kind"] == "mc" and not used_mc):
            continue
        if stage["kind"] == "mc":
            mc_datasets.append(dataset)
        if identifier in complete:
            continue
        if dataset == "exfever" and not execution.decisions.get("exfever_order"):
            execution.held.add("EX-FEVER 的抽取前簇顺序")
            continue
        execution.stage = identifier
        if identifier not in phase_names(conn, "stage_started"):
            event(conn, "stage_started", stage=identifier)
        if stage["kind"] == "main":
            done = execution.run_main(stage, plan.models)
        else:
            prerequisite = "popqa" if dataset == "popqa" else "exfever-core"
            done = execution.mc_checks(stage, plan.models) and prerequisite in complete
        if done:
            complete.add(identifier)
            event(conn, "stage_complete", stage=identifier)
            if identifier in {"popqa", "exfever-evidence"}:
                execution.elapsed(dataset)
            execution.progress.show("运行中", identifier, force=True)
    active = {stage["id"] for stage in plan.spec["stages"] if used_mc or stage["kind"] == "main"} - cuts
    mc_complete = not used_mc or bool(get_events(conn, "mc_finals_complete"))
    if active <= complete and mc_complete and not execution.stops:
        if not get_events(conn, "generation_complete"):
            event(conn, "generation_complete", active_stages=sorted(active), cut_stages=sorted(cuts))
        return True
    return False


def run_mode(mode, begin_exfever=False):
    plan = Plan(mode)
    choices = ({"exfever_order": "qid-ascending", "popqa_p": "use_original", "audit_scope": "all",
                "holm": "exact_mcnemar_one_sided", "ec": "by_dataset_percentile95_preservation",
                "mc_ci": "paired_percentile"} if mode == "fake" else {})
    database = db_path(mode)
    database.parent.mkdir(parents=True, exist_ok=True)
    output = RAW / "fake" / "progress.md" if mode == "fake" else HERE / "progress.md"
    with connect(database) as conn:
        provenance = ledger_input_hashes(plan)
        if mode != "test":
            engineering = {key: value for key, value in provenance["files"].items()
                           if key.startswith("E2_main/") and key.endswith(".py")}
            for key in engineering:
                del provenance["files"][key]
            event(conn, "engineering_version", files=engineering)
        if mode == "test":
            bind_formal_revision(conn, provenance, read_decisions())
        else:
            bind(conn, provenance)
        if mode == "cal" and get_events(conn, "calibration_complete"):
            return True
        if mode == "fake" and get_events(conn, "fake_complete"):
            return True
        if mode == "test" and get_events(conn, "generation_complete"):
            return True
        if mode == "test":
            choices = saved_decisions(conn)
        factory = FakeHF if mode == "fake" else plan.backend()
        execution = Execution(plan, conn, output, choices, factory)
        event(conn, "session_started", pid=os.getpid(), mode=mode)
        started = monotonic()
        try:
            if mode == "cal":
                return calibration(execution)
            gate = execution.gate(plan.models) if mode == "fake" else read_json(GATE)
            if mode == "test" and not get_events(conn, "mc_gate"):
                event(conn, "mc_gate", **gate)
            if mode == "test":
                lead_with_exfever(execution, begin_exfever)
            if formal(execution, gate):
                if mode == "fake":
                    from summarize import render
                    new_file(RAW / "fake" / "results.md", render(plan, conn, choices))
                    event(conn, "fake_complete")
                execution.progress.show("生成阶段完成", force=True)
                return True
            notes = [f"待答复：{'、'.join(sorted(execution.held))}。"] if execution.held else []
            if execution.stops:
                notes.append(f"{len(execution.stops)} 个条件触发完整性停机，见交还记录。")
            execution.progress.show("独立部分已运行，等待交还答复", notes=notes, force=True)
            return False
        except Pause:
            execution.progress.show("收到 PAUSE，已写盘暂停", force=True)
            event(conn, "paused", mode=mode)
            return False
        except Deadline:
            event(conn, "deadline", mode=mode, stage=execution.stage)
            append("deviations.md", f"\n- {timestamp()}，触发 12-11 止损。记录保留，运行停止；"
                   "停止前只使用完成状态和机时。\n", "触发 12-11 止损")
            execution.progress.show("达到止损日期", force=True)
            return False
        except Exception as exc:
            event(conn, "failed", mode=mode, error=f"{type(exc).__name__}: {exc}")
            execution.progress.show("运行中断", notes=[f"{type(exc).__name__}：{exc}"], force=True)
            raise
        finally:
            event(conn, "session_elapsed", mode=mode, seconds=monotonic() - started)


def fake():
    check_preflight()
    with lock(RUN / "fake.lock"):
        if not run_mode("fake"):
            raise RuntimeError("假模型未完成，查看 raw/fake/progress.md")
    print("假模型完整流程及汇总完成。")


def worker(begin_exfever=False):
    with lock(RUN / "worker.lock"):
        signal.signal(signal.SIGTERM, lambda *_: PAUSE.touch())
        check_preflight()
        if not (RAW / "fake" / "results.md").exists():
            raise RuntimeError("启动正式管线前需要跑完假模型流程")
        if PAUSE.exists():
            return
        if not GATE.exists():
            ledger_state("校准演练中")
            take_machine()
            if not run_mode("cal"):
                ledger_state("校准演练暂停或待答复", handback=not PAUSE.exists())
                return
        # A resumed worker may be starting after a user has already resumed E1.
        generated = False
        if db_path("test").is_file():
            with connect(db_path("test"), read_only=True) as conn:
                generated = bool(get_events(conn, "generation_complete"))
        if not generated:
            take_machine()
            ledger_state("正式生成中")
            if not run_mode("test", begin_exfever):
                ledger_state("正式生成暂停或待答复", handback=not PAUSE.exists())
                return
        return_machine()
        from summarize import publish
        if not publish():
            ledger_state("正式生成完成，等待汇总口径", handback=True)
            append("progress.md", "\n正式生成已结束，等待设计对话明确汇总口径。\n",
                   "正式生成已结束，等待设计对话明确汇总口径")
            return
        append("progress.md", "\n正式汇总已交付。[结果](results.md) · [实测机时](timing.md)\n",
               "正式汇总已交付")
        ledger_state("已完成，待设计对话回看")
        ledger("set", "main", "--by", ROLE, "--to", "design", READY)
        ledger("check", "--repair")


def launch(begin_exfever=False):
    stop_if_paused()
    with lock(RUN / "launch.lock"):
        if locked(RUN / "worker.lock"):
            print("E2 后台进程已在运行。")
            return
        command = ["/usr/bin/caffeinate", "-is", sys.executable, "-u", "-B", str(HERE / "run_e2.py"), "worker"]
        if begin_exfever:
            command.append("--begin-exfever")
        with (RUN / "worker.log").open("ab") as log:
            process = subprocess.Popen(
                command,
                cwd=ROOT, stdin=subprocess.DEVNULL, stdout=log, stderr=subprocess.STDOUT, start_new_session=True,
            )
        for _ in range(40):
            if locked(RUN / "worker.lock"):
                print(f"E2 后台已启动，caffeinate PID {process.pid}。进度见 {HERE / 'progress.md'}")
                return
            if process.poll() is not None:
                raise RuntimeError(f"E2 启动失败，查看 {RUN / 'worker.log'}")
            sleep(0.1)
        print(f"E2 正在启动，caffeinate PID {process.pid}。")


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("action", choices=("fake", "start", "worker"))
    parser.add_argument("--begin-exfever", action="store_true")
    args = parser.parse_args()
    RUN.mkdir(exist_ok=True)
    if args.action == "fake":
        fake()
    else:
        {"start": launch, "worker": worker}[args.action](args.begin_exfever)


if __name__ == "__main__":
    main()
