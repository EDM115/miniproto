---
title: "miniproto.client.Client.refresh_dc_options"
description: "Fetch current Telegram data center routes and atomically persist them without changing accounts."
generated: true
editUrl: false
language: "python"
kind: "function"
qualified_name: "miniproto.client.Client.refresh_dc_options"
source_path: "src/miniproto/client.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/client.py#L2885"
aliases: ["miniproto.Client.refresh_dc_options"]
module: "miniproto.client"
---

## `miniproto.client.Client.refresh_dc_options()`

```python
refresh_dc_options() -> tuple[DCOption, ...]
```

Fetch current Telegram data center routes and atomically persist them without changing accounts.

Simultaneous callers share a request. Explicit refresh also works when automatic discovery is disabled.

**Raises:**

- <code>ConnectionError</code> – The client is disconnected.
- <code>[InvalidDatacenter](/reference/python/miniproto/errors/invaliddatacenter/)</code> – Telegram returned a missing or incompatible configuration.
- <code>ValueError</code> – The response has no usable endpoint for the active DC.
