"""Ticket #9: git clone repository cloner adapter."""

import subprocess

import pytest

from reelbot.git import GitRepositoryCloner


def run_git(*args: str, cwd=None) -> str:
    result = subprocess.run(
        ["git", *args],
        cwd=cwd,
        check=True,
        capture_output=True,
        text=True,
    )
    return result.stdout


def make_repository_with_history(path) -> None:
    path.mkdir()
    run_git("init", cwd=path)
    run_git("config", "user.email", "reelbot@example.com", cwd=path)
    run_git("config", "user.name", "Reelbot Test", cwd=path)
    run_git("config", "commit.gpgsign", "false", cwd=path)
    (path / "README.md").write_text("first", encoding="utf-8")
    run_git("add", "README.md", cwd=path)
    run_git("commit", "-m", "first commit", cwd=path)
    (path / "README.md").write_text("second", encoding="utf-8")
    run_git("add", "README.md", cwd=path)
    run_git("commit", "-m", "second commit", cwd=path)


def test_git_repository_cloner_clones_full_history_into_target_directory(tmp_path):
    source = tmp_path / "source"
    make_repository_with_history(source)
    target = tmp_path / "cloned"

    GitRepositoryCloner().clone(source.as_uri(), str(target))

    assert (target / "README.md").read_text(encoding="utf-8") == "second"
    history = run_git("-C", str(target), "log", "--format=%s")
    assert history.splitlines() == ["second commit", "first commit"]


def test_git_repository_cloner_raises_runtime_error_when_clone_fails(tmp_path):
    repository_url = (tmp_path / "missing").as_uri()
    target = tmp_path / "target"

    with pytest.raises(RuntimeError, match="git clone failed"):
        GitRepositoryCloner().clone(repository_url, str(target))
