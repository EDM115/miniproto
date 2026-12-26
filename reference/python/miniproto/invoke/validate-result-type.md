# miniproto.invoke.validate_result_type()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/invoke/validate-result-type/

## `miniproto.invoke.validate_result_type()`

```python
validate_result_type(result: object, expected_type: str | None, raw_request: object) -> None
```

Raise when a concrete TL response does not match the request result contract.

Responses can contain data constructors or primitives, never executable TL requests.

**Parameters:**

- **result** (<code>object</code>) – Decoded RPC result to validate.
- **expected_type** (<code>str | None</code>) – Declared TL result type or `None` when unavailable.
- **raw_request** (<code>object</code>) – Original request attached to a mismatch error for diagnostics.

**Raises:**

- <code>[ResultTypeMismatch](https://edm115.github.io/miniproto/reference/python/miniproto/errors/resulttypemismatch.md)</code> – If the concrete response has an incompatible type.
