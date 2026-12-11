"""Sync against a real (temporary) git remote: two clones = two devices."""

from __future__ import annotations

import subprocess
from pathlib import Path

import pytest

from app import gitsync
from app.config import load_local
from app.state.events import load_state, record


def git(cwd: Path, *args: str) -> str:
    p = subprocess.run(["git", *args], cwd=cwd, capture_output=True, text=True, encoding="utf-8")
    assert p.returncode == 0, p.stderr
    return p.stdout


@pytest.fixture
def two_clones(tmp_path, monkeypatch):
    for k, v in {
        "GIT_AUTHOR_NAME": "Test", "GIT_AUTHOR_EMAIL": "t@example.com",
        "GIT_COMMITTER_NAME": "Test", "GIT_COMMITTER_EMAIL": "t@example.com",
    }.items():
        monkeypatch.setenv(k, v)
    remote = tmp_path / "remote.git"
    git(tmp_path, "init", "--bare", "-b", "main", str(remote))
    a = tmp_path / "a"
    git(tmp_path, "clone", str(remote), str(a))
    git(a, "checkout", "-b", "main")
    (a / ".gitignore").write_text("settings.local.yaml\n", encoding="utf-8")
    (a / "state").mkdir()
    (a / "state" / ".gitkeep").touch()
    git(a, "add", "-A")
    git(a, "commit", "-m", "init")
    git(a, "push", "-u", "origin", "main")
    b = tmp_path / "b"
    git(tmp_path, "clone", str(remote), str(b))
    return a, b


def test_sync_moves_events_between_devices(two_clones):
    a, b = two_clones
    record(a / "state", "laptop", "diagnostic", concept="k", known=True)
    r = gitsync.sync(a, "laptop")
    assert r.ok, r.message
    assert "pushed" in r.message
    assert load_local(a).last_sync is not None

    record(b / "state", "desktop", "diagnostic", concept="j", known=True)
    r = gitsync.sync(b, "desktop")
    assert r.ok, r.message
    r = gitsync.pull(a)
    assert r.ok, r.message

    # Both devices replay the same merged history.
    sa, _ = load_state(a / "state")
    sb, _ = load_state(b / "state")
    assert [e.id for e in sa.events] == [e.id for e in sb.events]
    assert sa.known == {"k": True, "j": True}

    log = git(a, "log", "--format=%s")
    assert "sync laptop " in log and "sync desktop " in log


def test_status_counts(two_clones):
    a, _ = two_clones
    st = gitsync.status(a)
    assert st.is_repo and st.has_remote and st.unpushed == 0 and st.uncommitted == 0
    (a / "new.txt").write_text("x", encoding="utf-8")
    assert gitsync.status(a).uncommitted == 1
    git(a, "add", "-A")
    git(a, "commit", "-m", "local")
    assert gitsync.status(a).unpushed == 1


def test_sync_with_nothing_to_commit(two_clones):
    a, _ = two_clones
    r = gitsync.sync(a, "laptop")
    assert r.ok and "committed" not in r.message


def test_not_a_repo(tmp_path):
    assert not gitsync.pull(tmp_path).ok
    assert not gitsync.sync(tmp_path, "laptop").ok
    assert not gitsync.status(tmp_path).is_repo
