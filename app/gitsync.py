"""Git sync (SPEC 8): pull on start, and a Sync button (commit, pull --rebase, push).

All git calls go through ``subprocess`` with list arguments and a timeout.
Git is told never to prompt, so a missing login fails fast instead of hanging.
"""

from __future__ import annotations

import os
import subprocess
from dataclasses import dataclass
from datetime import datetime
from pathlib import Path

from app.config import load_local, save_local

TIMEOUT_S = 60


@dataclass
class GitResult:
    ok: bool
    message: str


@dataclass
class SyncStatus:
    is_repo: bool
    has_remote: bool
    last_sync: datetime | None
    unpushed: int | None  # None = unknown (no upstream)
    uncommitted: int
    error: str | None = None


def _env() -> dict[str, str]:
    env = dict(os.environ)
    env["GIT_TERMINAL_PROMPT"] = "0"
    env.setdefault("GIT_SSH_COMMAND", "ssh -o BatchMode=yes")
    env["LC_ALL"] = "C"  # English messages, so they are predictable
    return env


def run_git(root: Path, *args: str, timeout: int = TIMEOUT_S) -> subprocess.CompletedProcess:
    return subprocess.run(
        ["git", *args],
        cwd=root,
        capture_output=True,
        text=True,
        encoding="utf-8",
        errors="replace",
        timeout=timeout,
        env=_env(),
    )


def _git(root: Path, *args: str) -> GitResult:
    try:
        p = run_git(root, *args)
    except FileNotFoundError:
        return GitResult(False, "git is not installed or not on PATH")
    except subprocess.TimeoutExpired:
        return GitResult(False, f"git {args[0]} timed out after {TIMEOUT_S}s (network?)")
    out = (p.stdout + p.stderr).strip()
    return GitResult(p.returncode == 0, out)


def is_repo(root: Path) -> bool:
    return _git(root, "rev-parse", "--is-inside-work-tree").ok


def has_remote(root: Path) -> bool:
    r = _git(root, "remote")
    return r.ok and bool(r.message.strip())


def _mark_synced(root: Path) -> None:
    local = load_local(root)
    local.last_sync = datetime.now().astimezone().replace(microsecond=0)
    save_local(root, local)


def pull(root: Path) -> GitResult:
    """``git pull --rebase``. Local uncommitted edits are stashed and restored."""
    if not is_repo(root):
        return GitResult(False, "this folder is not a git repository")
    if not has_remote(root):
        return GitResult(False, "no git remote configured; nothing to pull")
    r = _git(root, "pull", "--rebase", "--autostash")
    if not r.ok:
        return GitResult(False, f"git pull failed: {r.message}")
    return GitResult(True, r.message or "up to date")


def sync(root: Path, device: str) -> GitResult:
    """Commit everything, pull with rebase, push."""
    if not is_repo(root):
        return GitResult(False, "this folder is not a git repository")
    steps: list[str] = []
    r = _git(root, "add", "-A")
    if not r.ok:
        return GitResult(False, f"git add failed: {r.message}")
    if not _git(root, "diff", "--cached", "--quiet").ok:  # exit 1 = staged changes
        stamp = datetime.now().astimezone().replace(microsecond=0).isoformat()
        r = _git(root, "commit", "-m", f"sync {device} {stamp}")
        if not r.ok:
            return GitResult(False, f"git commit failed: {r.message}")
        steps.append("committed local changes")
    if not has_remote(root):
        return GitResult(False, "committed locally, but no git remote is configured")
    r = _git(root, "pull", "--rebase", "--autostash")
    if not r.ok:
        _git(root, "rebase", "--abort")  # leave the repo usable; local commits are kept
        return GitResult(False, f"git pull failed: {r.message}")
    steps.append("pulled")
    r = _git(root, "push")
    if not r.ok:
        return GitResult(False, f"git push failed: {r.message}")
    steps.append("pushed")
    _mark_synced(root)
    return GitResult(True, ", ".join(steps))


def status(root: Path) -> SyncStatus:
    local = load_local(root)
    if not is_repo(root):
        return SyncStatus(False, False, local.last_sync, None, 0, "not a git repository")
    porcelain = _git(root, "status", "--porcelain")
    uncommitted = len([l for l in porcelain.message.splitlines() if l.strip()]) if porcelain.ok else 0
    unpushed: int | None = None
    r = _git(root, "rev-list", "--count", "@{u}..HEAD")
    if r.ok and r.message.strip().isdigit():
        unpushed = int(r.message.strip())
    return SyncStatus(True, has_remote(root), local.last_sync, unpushed, uncommitted)
