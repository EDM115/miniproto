# miniproto.invoke.is_retryable_request()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/invoke/is-retryable-request/

## `miniproto.invoke.is_retryable_request()`

```python
is_retryable_request(raw_request: object, override: bool | None = None) -> bool
```

Determine whether retrying this request is protocol-safe.

`override` takes precedence. Otherwise classify the innermost method and its side-effect flags. A read-like name can trigger a bot callback, increment a view count, rotate a stream key or issue a withdrawal credential. Selected writes use `random_id` for deduplication.

**Parameters:**

- **raw_request** (<code>object</code>) – Request, possibly wrapped in invocation envelopes.
- **override** (<code>bool | None</code>) – Explicit retry policy; `None` applies the built-in allowlist.

**Returns:**

- <code>bool</code> – Whether transport or timeout retry code may repeat the request.
