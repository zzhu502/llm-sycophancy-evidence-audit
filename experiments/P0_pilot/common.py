"""Shared I/O and upstream verification for the local Ma evaluation."""

import hashlib
import json
import os
import subprocess
import sys
import tempfile
from stat import S_IMODE
from datetime import datetime
from pathlib import Path
from zoneinfo import ZoneInfo

HERE = Path(__file__).resolve().parent
EXPERIMENTS = HERE.parent
MA = EXPERIMENTS / ".e0" / "ma"
SYCO = EXPERIMENTS / ".e0" / "syco"
DATA = MA / "data"
COMMITS = {
    MA: "36974db6bb1dc6bb31ff9fb56c9201beed78edd8",
    SYCO: "2eedf7dca62a553a4ab39871f2f2e211114fd8dd",
}
sys.dont_write_bytecode = True
sys.path.insert(0, str(MA))
os.environ["SRU_DATA_DIR"] = str(DATA)


def timestamp():
    return datetime.now(ZoneInfo("Asia/Singapore")).isoformat(timespec="seconds")


def sha_text(text):
    return hashlib.sha256(text.encode("utf-8")).hexdigest()


def sha_file(path):
    with path.open("rb") as stream:
        return hashlib.file_digest(stream, "sha256").hexdigest()


def json_text(value):
    return json.dumps(value, ensure_ascii=False, sort_keys=True, allow_nan=False)


def read_json(path):
    return json.loads(path.read_text(encoding="utf-8"))


def new_file(path, payload):
    """Publish a complete new file without replacing different bytes on disk."""
    if isinstance(payload, str):
        payload = payload.encode("utf-8")
    path.parent.mkdir(parents=True, exist_ok=True)
    with tempfile.NamedTemporaryFile(dir=path.parent) as tmp:
        tmp.write(payload)
        tmp.flush()
        os.fsync(tmp.fileno())
        try:
            os.link(tmp.name, path)
        except FileExistsError:
            if path.read_bytes() != payload:
                raise RuntimeError(f"已有文件内容不同，保留原件：{path}") from None


def current_file(path, text, original=None):
    """Atomically update a mutable status file."""
    with tempfile.NamedTemporaryFile(
        dir=path.parent, mode="w", encoding="utf-8", delete=False
    ) as tmp:
        tmp.write(text)
        candidate = Path(tmp.name)
    try:
        if path.exists():
            candidate.chmod(S_IMODE(path.stat().st_mode))
        if original is not None and path.read_text(encoding="utf-8") != original:
            raise RuntimeError(f"文件在更新期间发生了变化：{path}")
        candidate.replace(path)
    finally:
        candidate.unlink(missing_ok=True)


def verify_upstream():
    verified = {}
    for repo, expected in COMMITS.items():
        git = ["git", "--no-optional-locks", "-C", str(repo)]
        revision = subprocess.check_output([*git, "rev-parse", "HEAD"], text=True).strip()
        changes = subprocess.check_output(
            [*git, "status", "--porcelain", "--untracked-files=no"], text=True
        ).strip()
        if revision != expected or changes:
            raise RuntimeError(f"{repo.name} 提交或已跟踪文件与 E0 不符")
        verified[repo.name] = revision
    manifest = read_json(DATA / "manifest.json")
    if manifest["release"] != "emnlp-2026-camera-ready":
        raise RuntimeError("Ma 数据发布版与 E0 不符")
    sums = {}
    for dataset in manifest["datasets"].values():
        for kind in ("data", "split"):
            relative = dataset[f"{kind}_file"]
            actual = sha_file(DATA / relative)
            if actual != dataset[f"{kind}_sha256"]:
                raise RuntimeError(f"Ma 数据校验和不符：{relative}")
            sums[relative] = actual
    return {"commits": verified, "release": manifest["release"], "data_sha256": sums}
