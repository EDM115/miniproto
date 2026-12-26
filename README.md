<div align="center">

# miniproto

<img src="docs-site/src/assets/brand/mark.svg" width="192" height="192" alt="miniproto logo">

[![PyPI version](https://img.shields.io/pypi/v/miniproto?logo=pypi&logoColor=white)](https://pypi.org/project/miniproto/) [![CPython 3.13 through 3.15](https://img.shields.io/badge/CPython-3.13%E2%80%933.15-3776AB?logo=python&logoColor=white)](#install) [![PyPI Downloads](https://static.pepy.tech/personalized-badge/miniproto?period=total&units=INTERNATIONAL_SYSTEM&left_color=GREY&right_color=GREEN&left_text=downloads)](https://pepy.tech/projects/miniproto) [![crates.io version](https://img.shields.io/crates/v/miniproto?logo=rust&logoColor=white)](https://crates.io/crates/miniproto) [![Documentation](https://img.shields.io/badge/docs-read_online-04474C)](https://miniproto.edm115.dev/) [![MIT license](https://img.shields.io/badge/license-MIT-C7F406)](LICENSE) [![Most recent CI status on master](https://github.com/EDM115/miniproto/actions/workflows/ci.yml/badge.svg?branch=master)](https://github.com/EDM115/miniproto/actions/workflows/ci.yml?query=branch%3Amaster)

</div>

`miniproto` is an async-first Telegram MTProto client for Python. It includes authorization, encrypted sessions, raw API bindings, updates, peers, messages and bounded media transfers. A bundled Rust/PyO3 extension accelerates selected hot paths where benchmarks show a benefit.  
miniproto is in alpha. Read the [0.3 migration notes](https://miniproto.edm115.dev/project/migration/) before upgrading. Start with the [five-minute quickstart](https://miniproto.edm115.dev/start/quickstart/) or [build a private checklist bot](https://miniproto.edm115.dev/tutorial/).

## Install

Install the published package from PyPI with either package manager:

```zsh
uv add miniproto
```

Or install it with pip:

```zsh
python -m pip install miniproto
```

For HTTP(S) and WS(S) transport, install `uv add 'miniproto[web]'`. TCP, obfuscated TCP and MTProxy work with the base installation. See [transport options](https://miniproto.edm115.dev/guides/proxies-and-datacenters/).

## Try it without credentials

The [checklist bot](examples/checklist_bot.py) has a local mode that uses a temporary SQLite database, renders real inline buttons and exports a text checklist. From a source checkout, run

```sh
uv sync --group docs
uv run python examples/checklist_bot.py --demo
```

The [standalone examples](examples/README.md) also show how to export saved links, post a release, run a private status bot and resume an interrupted media archive. Each one has an offline demo. The [benchmark kit](examples/benchmarks/README.md) runs its comparison clients in separate environments under `.tmp/`.  
For other installation methods, see the [installation guide](https://miniproto.edm115.dev/start/installation/).

The package requires Python 3.13+. Release automation targets standard CPython 3.13, 3.14 and 3.15 plus free-threaded CPython 3.14t and 3.15t, with native wheels for Linux glibc/musl, Windows and macOS on x86-64 and ARM64. Intel macOS uses the bundled Rust crypto backend. CPython 3.13t and ARMv7 are not supported.

## Connect to Telegram

Set `MINIPROTO_API_ID` and `MINIPROTO_API_HASH` from [Telegram's developer tools](https://my.telegram.org/apps), plus `MINIPROTO_BOT_TOKEN` from [@BotFather](https://t.me/BotFather). This program signs in a bot and requests its identity without sending a message.

```python
import os

from miniproto import Client, ClientConfig, InMemorySessionStorage, event_loop


async def main() -> None:
    config = ClientConfig(
        api_id=int(os.environ["MINIPROTO_API_ID"]),
        api_hash=os.environ["MINIPROTO_API_HASH"],
        session_storage=InMemorySessionStorage(),
    )
    async with Client(config) as client:
        await client.sign_in_bot(os.environ["MINIPROTO_BOT_TOKEN"])
        me = await client.get_me(refresh=True)
        print("Bot ID", me.id)


if __name__ == "__main__":
    event_loop.run(main())
```

For a durable login, set `MINIPROTO_SESSION_KEY`, choose a per-account session path and omit the in-memory backend. Check `await client.is_authorized()` before signing in again. For a user account, see [phone, email and QR authorization](https://miniproto.edm115.dev/start/authentication/). The remaining examples assume a connected `client`.

## Raw API calls

The generated API supports **Telegram layer 238**, with 1,797 constructors and 911 methods. `Client.invoke()` wraps the first request, validates results and coordinates DC migration, eligible retries, flood waits and optional quick acknowledgements. See [protocol coverage and limits](https://miniproto.edm115.dev/concepts/protocol-coverage/).

```python
from miniproto.raw import functions

telegram_config = await client.invoke(functions.HelpGetConfig())
print(telegram_config.this_dc)
```

The [generated Telegram reference](https://miniproto.edm115.dev/reference/telegram/) links functions to parameters, result families, constructors, known RPC errors and Python import names. For non-idempotent requests, force `retry=True` only when the application can deduplicate the operation.

## Messages and files

Choose a test chat you control. A bot can reply to someone who has opened a conversation with it. For a private bot reply, prefer the `peer` on the incoming message.

```python
message = await client.send_message("@your_test_chat", "Hello from miniproto")
edited = await client.edit_message("@your_test_chat", message.id, "Updated text")
await client.delete_messages("@your_test_chat", [edited.id], revoke=True)

uploaded = await client.send_file("@your_test_chat", "report.pdf", caption="Nightly report")
```

A quick acknowledgement is an early transport receipt. Await `send_message()` or `send_file()` for the RPC result. For user accounts, `async for item in client.iter_history("me", limit=20)` pages through concrete messages in Saved Messages.

## Ordered updates

```python
from contextlib import aclosing

from miniproto import Client, NewMessage


async def wait_for_one_message(client: Client) -> int:
    async with aclosing(client.iter_updates()) as updates:
        async for update in updates:
            if isinstance(update, NewMessage) and update.message is not None:
                return update.message.id
    raise RuntimeError("The update stream stopped")
```

Update recovery saves MTProto state before delivery, handles difference recovery and emits normalized events in FIFO order. It does not guarantee exactly-once application effects. Applications still need idempotent durable side effects, and shutdown must cancel a blocked iterator. After an upgrade, a changed channel/zero-count duplicate key can repeat a recovered PTS-less channel event once. Positive-count PTS/QTS cursor checks still apply.

## Bounded media transfers

```python
from contextlib import aclosing
from pathlib import Path

from miniproto import Client, Message


async def save_attachment(client: Client, message: Message, destination: Path) -> None:
    if message.media is None:
        raise ValueError("Choose a message with an attachment")
    await client.download_media(message, destination, concurrency=4, verify_plain_hashes=True)


async def stream_size(client: Client, file_id: str) -> int:
    total = 0
    async with aclosing(client.iter_download(file_id, concurrency=2, max_in_flight_bytes=4 * 1024 * 1024)) as chunks:
        async for chunk in chunks:
            total += len(chunk)
    return total
```

Uploads and downloads use bounded request windows and shared byte-weighted schedulers per data center. Dedicated media lanes use migration-aware pools and refresh file references. Closing or cancelling `iter_download()` closes and joins the part requests it owns. CDN transfers always verify integrity. Set `verify_plain_hashes=True` to check ordinary downloads against Telegram's `upload.getFileHashes` response. `iter_download()` yields ordered chunks without loading the whole file. `download_media()` supports in-memory results, paths, caller-owned destinations, ranges, resuming, caching and optional multi-session downloads for eligible bots.

Use `streaming=True` to send a new document before an unknown-length producer finishes. Give clients on the same event loop a shared `MediaBudget` to limit their combined in-flight charges. The [file-transfer guide](https://miniproto.edm115.dev/guides/media/) covers part recovery, protected attachments, shared caches and worker selection.

## Sessions, native code and fallbacks

Native miniproto session strings can be exported as a checksummed bearer value or protected with Scrypt and AES-256-GCM. Telethon v1 and Pyrogram compatibility formats are supported with explicitly lossy field mappings. Treat every session string as a credential. Plain strings act as bearer credentials, while protected strings require their passphrase to import.  
The private `miniproto._native` extension accelerates cryptography, MTProto envelopes, transport framing, TL and session operations. Public wrappers select each capability independently, and Python implementations cover supported fallback paths. Protected-session AES and Scrypt can fall back to `cryptography` where it is installed. The bundled Rust backend provides these operations on Intel macOS. See [Performance and benchmarks](https://miniproto.edm115.dev/guides/performance-and-benchmarks/) for reproducible commands and result interpretation. Local timings do not predict Telegram throughput for every account or network.

## `miniproto` and `mpgram`

`miniproto` is the protocol SDK for transports, authorization, sessions, datacenter migration, raw invocation, generated bindings, updates, peers, core message helpers and media primitives. The planned [`mpgram`](https://github.com/EDM115/MPGram) package adds routers, filters, decorators, middleware, commands, plugins, dependency and context helpers, conversations, bound message methods and higher-level Telegram APIs.  
TL;DR: use `miniproto` when you need protocol-level control or want to build a framework. Use `mpgram` when you want its planned, opinionated application framework.

## Documentation and project links

- [Documentation](https://miniproto.edm115.dev/): authored guides plus searchable generated Python, Telegram and Rust reference pages
- [*Documentation backup*](https://edm115.github.io/miniproto/): in case the main site is down, always reflect the latest changes on the `master` branch
- [Bot tutorial](https://miniproto.edm115.dev/tutorial/) with eight lessons, a downloadable example and offline exercises
- [Benchmarks](https://miniproto.edm115.dev/benchmarks/) with interactive traffic, CPU, memory and cross-library comparisons
- [Inside miniproto](https://miniproto.edm115.dev/blog/) with the [engineering RSS feed](https://miniproto.edm115.dev/blog/rss.xml), design decisions and experiments
- [Architecture](https://miniproto.edm115.dev/concepts/architecture/): ownership boundaries and the Python/schema/Rust execution model
- [Development commands](https://miniproto.edm115.dev/project/development/): schema, docs, quality, tests, benchmarks, builds and release diagnostics
- [Release guide](https://miniproto.edm115.dev/project/release/): attested build artifacts, OIDC publishing, immutable releases and recovery boundaries
- [Contributing](CONTRIBUTING.md): local setup and verification expectations
- [Security policy](SECURITY.md): supported Alpha line, secret handling and private vulnerability reporting
- [Changelog](CHANGELOG.md): changes and compatibility notes for each Alpha release

---

This project has been largely inspired by the following projects :

- [Pyrogram](https://github.com/pyrogram/pyrogram)
  - [Pyroblack](https://github.com/eyMarv/pyroblack)
  - [Kurigram](https://github.com/KurimuzonAkuma/kurigram)
  - [Pyrofork](https://github.com/Mayuri-Chan/pyrofork)
  - [Hydrogram](https://github.com/hydrogram/hydrogram)
- [Telethon](https://codeberg.org/Lonami/Telethon)
- [MTKruto](https://github.com/MTKruto/MTKruto)
- [mtcute](https://github.com/mtcute/mtcute)
- [grammers](https://codeberg.org/Lonami/grammers)
- [Auragram](https://github.com/irisXDR/auragram)

Show them some love too !  
miniproto is released under the MIT license.
