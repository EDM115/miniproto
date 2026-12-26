---
title: "6. Export a file"
description: "Convert every open task into UTF-8 bytes and send the result as a named document."
slug: /tutorial/export/
generated: false
---

Add a task with `/add Buy tea 🍵`. Send `/export`, download `checklist.txt` and open it. Your emoji should still be there.

## Build the file locally

Save `try_export.py` and run `uv run python try_export.py`.

```python title="try_export.py"
from checklist_bot import export_text, panel

tasks = [(i, f"Tea {i} 🍵") for i in range(1, 13)]
text, markup = panel(tasks)
payload = export_text(tasks)
assert len(markup.rows) == 8
assert len(payload.decode("utf-8").splitlines()) == 12
assert payload.endswith("[ ] Tea 12 🍵\n".encode("utf-8"))
assert export_text([]) == b"No open tasks.\n"
print(text)
print(len(payload), "bytes in the export")
```

The keyboard uses the first eight rows. The export uses the full list. UTF-8 can take several bytes for a single character, so measure `len(payload)` when you need the file size. The empty list has a useful text representation too.

## Send the document

This is the entire export operation as a reusable async function.

```python
import asyncio

from checklist_bot import Checklist, export_text
from miniproto import Client, Message, Peer


async def send_export(client: Client, store: Checklist) -> Message:
    tasks = await asyncio.to_thread(store.change)
    return await client.send_file(
        Peer(id=store.owner, kind="user"), export_text(tasks), file_name="checklist.txt", mime_type="text/plain"
    )
```

`send_file()` accepts bytes directly. It uploads the bytes in parts, sends the resulting media and returns a normalized `Message` after the RPC completes. An upload finishing only tells you that the server received the temporary file. The final send can still fail.  
A text list with at most 20 short labels fits comfortably in memory. For larger files, use a path or a [streaming source](../guides/media.md). With `streaming=True`, the producer can start sending document parts before the final size is known.  
The downloaded document contains private task text. The encrypted session protects credentials. It offers no protection for files you export. Use harmless data in the exercise and clean up your test chat and local downloads when you're done.  
Next, [test the entire command and callback path](./testing.md).
