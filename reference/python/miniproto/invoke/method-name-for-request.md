# miniproto.invoke.method_name_for_request()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/invoke/method-name-for-request/

## `miniproto.invoke.method_name_for_request()`

```python
method_name_for_request(request: object) -> str
```

Return the innermost wrapped request class's Telegram-qualified method name.

**Parameters:**

- **request** (<code>object</code>) – Raw request, optionally nested in Telegram invocation envelopes.
