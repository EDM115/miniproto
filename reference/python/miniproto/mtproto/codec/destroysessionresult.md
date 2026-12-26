# miniproto.mtproto.codec.DestroySessionResult

Source: https://edm115.github.io/miniproto/reference/python/miniproto/mtproto/codec/destroysessionresult/

## `miniproto.mtproto.codec.DestroySessionResult`

```python
DestroySessionResult(session_id: int, destroyed: bool) -> None
```

Server reply identifying the session whose deletion was requested.

**Parameters:**

- **session_id** (<code>int</code>) – Identifier of the target session.
- **destroyed** (<code>bool</code>) – Whether the server removed the session.
