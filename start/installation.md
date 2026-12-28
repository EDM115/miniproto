# Installation

Source: https://edm115.github.io/miniproto/start/installation/

Choose a standard build of CPython 3.13, 3.14 or 3.15, or a free-threaded build of 3.14t or 3.15t. For a first project, standard CPython 3.14 is a good starting point. Published [wheels](https://pypi.org/project/miniproto/#files) include the Rust extension. Check for a wheel matching your operating system, CPU and interpreter.

## Install in an application

In an existing [uv](https://docs.astral.sh/uv/) project, run

```sh
uv add miniproto
uv run python -c "from importlib.metadata import version; print(version('miniproto'))"
```

If you use pip, activate a virtual environment first. From that environment, run

```sh
python -m pip install miniproto
python -c "from importlib.metadata import version; print(version('miniproto'))"
```

These pages describe the 0.3 release line. Check the printed version before using a new feature. If the release you want hasn't reached your package index, use the matching source checkout below. The package is in alpha, so pin a version for a repeatable application build.

## Choose a transport

The standard installation includes TCP, obfuscated TCP and MTProxy support. For HTTP, HTTPS, WebSocket or secure WebSocket, install the additional web protocol parsers.

```sh
uv add 'miniproto[web]'
```

With pip, use `python -m pip install 'miniproto[web]'`. Continue with the [transport guide](https://edm115.github.io/miniproto/guides/proxies-and-datacenters.md) if you need to change the default connection.

## Verify the environment

Save `check_install.py` and run `uv run python check_install.py` or `python check_install.py`. This check stays offline.

```python
from importlib.metadata import version

from miniproto.crypto.native import native_available
from miniproto.raw.functions import HelpGetConfig

request = HelpGetConfig()
assert HelpGetConfig.deserialize(request.serialize()) == request
print("miniproto", version("miniproto"))
print("Rust baseline available", native_available())
```

If the second line ends in `False`, follow [native extension diagnosis](https://edm115.github.io/miniproto/guides/native-extension.md). Many operations support a Python path. Some platforms, including Intel macOS, rely on bundled Rust for cryptography.

## Install from a checkout

Build the local package with Python 3.13+ and Rust 1.101 or newer. CI uses Rust 1.101.0. In the repository root, run

```sh
uv sync --group docs
uv run python examples/checklist_bot.py --demo
```

This installs the default development tools and the documentation group, including the web extra's dependencies. For reference generation and Rust checks, see [development commands](https://edm115.github.io/miniproto/project/development.md).

## Application credentials

Create an application through [Telegram's API development tools](https://my.telegram.org/apps). Use your own API ID and hash. A bot also needs its token from [@BotFather](https://t.me/BotFather). A user signs in with a phone challenge or QR approval.  
The examples read `MINIPROTO_API_ID`, `MINIPROTO_API_HASH` and `MINIPROTO_BOT_TOKEN` from your environment and explicitly pass those values to the client. The default encrypted SQLite backend reads `MINIPROTO_SESSION_KEY` if you haven't supplied a constructor key. Protect all four. The [private bot setup](https://edm115.github.io/miniproto/tutorial/connect.md) walks through a local environment file.  
**Next** · [Verify a bot login](https://edm115.github.io/miniproto/start/quickstart.md) or [try the offline tutorial](https://edm115.github.io/miniproto/tutorial/run-locally.md).
