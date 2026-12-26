# miniproto.invoke.RawSender.request()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/invoke/rawsender/request/

## `miniproto.invoke.RawSender.request()`

```python
request(body: bytes | object, *, content_related: bool = True, retry_safe: bool, request_timeout: float | None = None) -> object
```

Send one RPC body, applying sender-specific timeout and retry behavior.

**Parameters:**

- **body** (<code>bytes | object</code>) – Raw TL request object or its already encoded bytes.
- **content_related** (<code>bool</code>) – Whether MTProto must allocate content-related sequencing.
- **retry_safe** (<code>bool</code>) – Whether transport/request retries may repeat this request.
- **request_timeout** (<code>float | None</code>) – Per-request timeout in seconds; `None` uses sender defaults.
