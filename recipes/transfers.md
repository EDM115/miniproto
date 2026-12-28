# Upload, stream and verify files

Source: https://edm115.github.io/miniproto/recipes/transfers/

These functions take an already connected, authorized `Client` and media you have permission to access. See the [login guide](https://edm115.github.io/miniproto/start/authentication.md) for the surrounding client context.

## Publish a download atomically

```python
from pathlib import Path

from miniproto import Client


async def save_document(client: Client, media: object, path: Path) -> None:
    await client.download_media(media, path, concurrency=4, verify_plain_hashes=True)
```

A fresh path uses a staging file in the same directory. With a known size, independent ranges can be written as they arrive. A failed transfer leaves an existing destination intact. Use `resume=True` only when you know that the existing prefix belongs to the same file. [Integrity verification](https://edm115.github.io/miniproto/guides/media.md#verify-ordinary-downloads) can add extra RPCs at the edges of a range.

## Inspect the first 64 KiB

```python
from contextlib import aclosing

from miniproto import Client


async def prefix(client: Client, file_id: str) -> bytes:
    data = bytearray()
    stream = client.iter_download(file_id, offset=0, limit=64 * 1024, part_size=16 * 1024, concurrency=2)
    async with aclosing(stream):
        async for part in stream:
            data.extend(part)
    return bytes(data)
```

Use a range known to fit the file. A finite target can fail if the server stops short. For a file whose length you don't know, omit `limit` and break once you have enough bytes, slicing the last chunk to the desired length. `aclosing` joins work owned by the iterator even after an early return. A shared cache owns its own producers.

## Hash a large file without keeping it

```python
import asyncio
import hashlib
from contextlib import aclosing

from miniproto import Client


async def content_digest(client: Client, media: object) -> str:
    digest = hashlib.sha256()
    async with aclosing(client.iter_download(media, max_in_flight_bytes=4 * 1024 * 1024)) as stream:
        async for part in stream:
            await asyncio.to_thread(digest.update, part)
    return digest.hexdigest()
```

Chunks arrive in order. This computes a digest for your application. Compare it with a trusted expected value to detect a mismatch. The separate `verify_plain_hashes` option checks Telegram's declared intervals.

## Send a document while producing it

```python
from collections.abc import AsyncIterable

from miniproto import Client, Message, Peer


async def report(client: Client, target: Peer, rows: AsyncIterable[str]) -> Message:
    async def content():
        yield b"Daily report\n"
        async for row in rows:
            yield (row.rstrip("\n") + "\n").encode("utf-8")

    return await client.send_file(
        target, content(), file_name="report.txt", mime_type="text/plain", streaming=True, concurrency=2
    )
```

A streamed document can start uploading as soon as the first full part is available. If your producer fails or Telegram needs a missing part after finalization, you may need to regenerate the document. For a retryable snapshot, write a private file first and use a measured upload. [Upload options](https://edm115.github.io/miniproto/guides/media.md#upload) explain size and progress behavior.

## Download two files together

```python
import asyncio
from pathlib import Path

from miniproto import Client


async def download_pair(client: Client, first: object, second: object, directory: Path) -> None:
    async with asyncio.TaskGroup() as tasks:
        tasks.create_task(client.download_media(first, directory / "first.bin", concurrency=2))
        tasks.create_task(client.download_media(second, directory / "second.bin", concurrency=2))
```

The two transfers share the client's per-DC download scheduler when routed to the same DC. A task-group failure cancels unfinished work. A file already published by the other task remains on disk. If the two outputs must change together, stage them in an application-owned directory and publish a separate manifest when both succeed.  
For many files, bound the number of top-level tasks too. For several clients on one event loop, use [one shared byte budget](https://edm115.github.io/miniproto/guides/media.md#scheduling-and-fairness).
