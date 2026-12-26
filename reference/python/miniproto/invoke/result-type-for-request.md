# miniproto.invoke.result_type_for_request()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/invoke/result-type-for-request/

## `miniproto.invoke.result_type_for_request()`

```python
result_type_for_request(raw_request: object) -> str | None
```

Return the innermost request's declared TL `RESULT_TYPE`, when available.

**Parameters:**

- **raw_request** (<code>object</code>) – Constructor-backed Telegram request whose class may declare a result type.
