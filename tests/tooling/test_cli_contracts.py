from __future__ import annotations

import subprocess
import sys
import tomllib
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[2]
TASKS = tomllib.loads((ROOT / "pyproject.toml").read_text(encoding="utf-8"))["tool"]["poe"]["tasks"]


@pytest.mark.parametrize("task", sorted(TASKS))
def test_repository_task_forwards_help_without_running_the_operation(task: str) -> None:
    result = subprocess.run(  # noqa: S603 - the current interpreter runs the configured checkout task
        [sys.executable, "-m", "poethepoet", "-q", task, "--help"], cwd=ROOT, capture_output=True, text=True, timeout=45
    )
    assert result.returncode == 0, result.stderr
    assert "usage:" in result.stdout.casefold()
