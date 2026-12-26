# miniproto.client.Client.disconnect()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/client/client/disconnect/

## `miniproto.client.Client.disconnect()`

```python
disconnect() -> None
```

Stop updates, senders, schedulers, auxiliary clients and session storage.

Cleanup attempts continue after individual failures, then the first captured error is re-raised. Successful storage closure prevents reusing this client. Update iterators receive no end marker. Cancel a waiting consumer yourself.

**Raises:**

- <code>Exception</code> – The first failure encountered while stopping client resources.
