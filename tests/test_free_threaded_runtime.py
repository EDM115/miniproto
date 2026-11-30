from __future__ import annotations

import subprocess
import sys
from pathlib import Path

import pytest

ROOT = Path(__file__).resolve().parents[1]


def test_native_runtime_import_and_protected_sessions_do_not_require_cryptography() -> None:
    script = r"""
import importlib.abc
import importlib.util
import sys
from pathlib import Path

source = Path(sys.argv[1])
sys.path.insert(0, str(source))
gil_enabled = sys._is_gil_enabled()


class BlockCryptography(importlib.abc.MetaPathFinder):
    def find_spec(self, fullname, path, target=None):
        if fullname == "cryptography" or fullname.startswith("cryptography."):
            raise ModuleNotFoundError("cryptography intentionally blocked", name=fullname)
        return None


sys.meta_path.insert(0, BlockCryptography())

import miniproto
assert Path(miniproto.__file__).resolve().parent == source / "miniproto"
if importlib.util.find_spec("miniproto._native") is None:
    sys.exit(77)
from miniproto import _native

record = miniproto.SessionRecord()
protected = miniproto.export_session_string(record, passphrase="free-threaded acceptance")
assert miniproto.import_session_string(protected, passphrase="free-threaded acceptance") == record
assert _native.native_available()
assert sys._is_gil_enabled() == gil_enabled
assert "cryptography" not in sys.modules
"""
    gil_args = [] if sys._is_gil_enabled() else ["-X", "gil=0"]
    completed = subprocess.run(  # noqa: S603 - fixed current-interpreter command validates an isolated import.
        [sys.executable, "-I", *gil_args, "-c", script, str(ROOT / "src")],
        cwd=ROOT,
        text=True,
        capture_output=True,
        check=False,
    )

    if completed.returncode == 77:
        pytest.skip("native extension is not built in this source checkout")
    assert completed.returncode == 0, completed.stderr
