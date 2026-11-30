"""Exercise the installed distribution with the selected interpreter in isolated mode."""

from __future__ import annotations

import os
import secrets
import shutil
import subprocess
import sys
import sysconfig
from concurrent.futures import ThreadPoolExecutor
from importlib.metadata import distribution
from importlib.util import find_spec

import miniproto
from miniproto import _native


def main() -> None:
    """Check the wheel payload, runtime dependencies, GIL state and native thread safety."""
    package = distribution("miniproto")
    assert not any(path.parts[0] == "tools" for path in package.files or ())
    for entry in package.entry_points.select(group="console_scripts"):
        assert entry.module.startswith("miniproto.")
        executable = shutil.which(entry.name, path=sysconfig.get_path("scripts"))
        assert executable is not None
        subprocess.run([executable, "--help"], check=True)  # noqa: S603 - executable from the installed wheel

    free_threaded = os.environ["EXPECT_FREE_THREADED"].lower() == "true"
    assert bool(sysconfig.get_config_var("Py_GIL_DISABLED")) == free_threaded
    assert sys._is_gil_enabled() != free_threaded
    assert (find_spec("cryptography") is not None) == (os.environ["EXPECT_CRYPTOGRAPHY"].lower() == "true")
    assert find_spec("winloop" if sys.platform == "win32" else "uvloop") is not None
    assert _native.native_available()
    record = miniproto.SessionRecord()
    passphrase = secrets.token_urlsafe()
    protected = miniproto.export_session_string(record, passphrase=passphrase)
    assert miniproto.import_session_string(protected, passphrase=passphrase) == record
    payload = b"abc"
    with ThreadPoolExecutor(max_workers=8) as executor:
        assert all(result == b"\x03abc" for result in executor.map(_native.tl_encode_bytes, (payload,) * 256))


if __name__ == "__main__":
    main()
