---
title: "miniproto.media.scheduler.MediaBudget"
description: "Share a ceiling on in-flight media request bytes across clients on one event loop."
generated: true
editUrl: false
language: "python"
kind: "class"
qualified_name: "miniproto.media.scheduler.MediaBudget"
source_path: "src/miniproto/media/scheduler.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/media/scheduler.py#L95"
aliases: ["miniproto.MediaBudget","miniproto.media.MediaBudget"]
module: "miniproto.media.scheduler"
---

## `miniproto.media.scheduler.MediaBudget`

```python
MediaBudget(max_bytes: int) -> None
```

Share a ceiling on in-flight media request bytes across clients on one event loop.

Pass the same object to each participating client or scheduler registry. Every upload and download counts against both its own DC limit and this ceiling, including CDN requests. A queued request holds neither capacity nor an operation slot. The budget counts rounded wire requests, excluding source buffers, completed parts, and other process memory.

Transfers compete by charged bytes within each priority. After eight foreground grants, background work gets the next opportunity. Small requests can use spare capacity until a larger request earns its turn, then capacity drains to admit it. A blocked DC never reserves capacity on another DC.

Use one running loop while permits or queued requests exist. The budget can move to another loop after draining. Closing a client cancels only its own waiters. Live permits keep their charge until released.

Set the combined upload and download ceiling.

**Parameters:**

- **max_bytes** (<code>int</code>) – Maximum charged bytes across all participating clients, at least 64 KiB. Choose enough for the largest individual wire request rounded up to 64 KiB.

**Raises:**

- <code>ValueError</code> – If the limit is not an integer of at least one scheduler unit.
