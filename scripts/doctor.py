"""Environment and sync health check.

Usage:  uv run python scripts/doctor.py
"""

from __future__ import annotations

import platform
import shutil
import subprocess
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parent.parent
sys.path.insert(0, str(ROOT))

from app import gitsync  # noqa: E402
from app.config import load_local  # noqa: E402
from app.content.validate import validate_all  # noqa: E402
from app.state.events import read_events, replay  # noqa: E402

problems = 0


def line(status: str, what: str, detail: str = "") -> None:
    global problems
    if status == "FAIL":
        problems += 1
    print(f"[{status:<4}] {what}" + (f": {detail}" if detail else ""))


def check_tools() -> None:
    v = sys.version_info
    if (v.major, v.minor) == (3, 12):
        line("OK", "Python", platform.python_version())
    else:
        line("FAIL", "Python", f"{platform.python_version()} (expected 3.12; run via `uv run`)")
    uv = shutil.which("uv")
    if uv:
        out = subprocess.run([uv, "--version"], capture_output=True, text=True, encoding="utf-8")
        line("OK", "uv", out.stdout.strip())
    else:
        line("FAIL", "uv", "not found on PATH")
    git = shutil.which("git")
    if git:
        out = subprocess.run([git, "--version"], capture_output=True, text=True, encoding="utf-8")
        line("OK", "git", out.stdout.strip())
    else:
        line("FAIL", "git", "not found on PATH")


def check_git() -> None:
    if not gitsync.is_repo(ROOT):
        line("FAIL", "git repository", "this folder is not a git repository")
        return
    remote = gitsync.run_git(ROOT, "remote", "get-url", "origin")
    if remote.returncode == 0:
        line("OK", "git remote", remote.stdout.strip())
    else:
        line("FAIL", "git remote", "no 'origin' remote configured")
        return
    fetch = gitsync.run_git(ROOT, "fetch", "--quiet")
    if fetch.returncode != 0:
        line("WARN", "git fetch", (fetch.stderr or fetch.stdout).strip() or "failed (offline?)")
    counts = gitsync.run_git(ROOT, "rev-list", "--left-right", "--count", "HEAD...@{u}")
    if counts.returncode == 0:
        ahead, behind = (int(x) for x in counts.stdout.split())
        line("OK" if ahead == 0 else "WARN", "unpushed commits", str(ahead) + (" (press Sync)" if ahead else ""))
        line("OK" if behind == 0 else "WARN", "commits behind remote", str(behind) + (" (press Sync)" if behind else ""))
    else:
        line("WARN", "upstream", "current branch has no upstream branch")
    status = gitsync.run_git(ROOT, "status", "--porcelain")
    n = len([l for l in status.stdout.splitlines() if l.strip()])
    line("OK" if n == 0 else "WARN", "uncommitted changes", str(n))


def check_device() -> None:
    local = load_local(ROOT)
    if local.device_id:
        line("OK", "device id", local.device_id)
    else:
        line("WARN", "device id", "not set yet; start the app once and enter a device name")
    line("OK" if local.last_sync else "WARN", "last sync (this device)", str(local.last_sync or "never"))


def check_validator() -> None:
    report = validate_all(ROOT)
    if report.ok:
        line("OK", "validator", f"0 errors, {len(report.warnings)} warning(s)")
    else:
        line("FAIL", "validator", f"{len(report.errors)} error(s); run: uv run python scripts/validate.py")


def check_events() -> None:
    loaded = read_events(ROOT / "state")
    if not loaded.files:
        line("OK", "event logs", "none yet")
        return
    state = replay(loaded.events)
    for name, count in loaded.files.items():
        device = name.removeprefix("events-").removesuffix(".jsonl")
        last = state.last_ts_by_device.get(device)
        line("OK", f"events {name}", f"{count} event(s), last {last.isoformat() if last else 'none'}")
    if loaded.problems:
        line("WARN", "event logs", f"{len(loaded.problems)} unreadable line(s) skipped")


def main() -> int:
    if hasattr(sys.stdout, "reconfigure"):
        sys.stdout.reconfigure(encoding="utf-8")
    print(f"Study Companion doctor ({ROOT})\n")
    check_tools()
    check_git()
    check_device()
    check_validator()
    check_events()
    print(
        "\nRule for two machines: compile content (the /ingest, /build-... commands) on one\n"
        "machine at a time, and press Sync (or git pull) before compiling. Then progress can\n"
        "never conflict, and content conflicts cannot happen either."
    )
    print("\nAll checks passed." if problems == 0 else f"\n{problems} problem(s) found.")
    return 0 if problems == 0 else 1


if __name__ == "__main__":
    sys.exit(main())
