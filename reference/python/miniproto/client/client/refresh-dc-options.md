# miniproto.client.Client.refresh_dc_options()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/client/client/refresh-dc-options/

## `miniproto.client.Client.refresh_dc_options()`

```python
refresh_dc_options() -> tuple[DCOption, ...]
```

Fetch current Telegram data center routes and atomically persist them without changing accounts.

Simultaneous callers share a request. Explicit refresh also works when automatic discovery is disabled.

**Raises:**

- <code>ConnectionError</code> – The client is disconnected.
- <code>[InvalidDatacenter](https://edm115.github.io/miniproto/reference/python/miniproto/errors/invaliddatacenter.md)</code> – Telegram returned a missing or incompatible configuration.
- <code>ValueError</code> – The response has no usable endpoint for the active DC.
