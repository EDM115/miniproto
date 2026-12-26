# miniproto.client.Client.is_authorized()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/client/client/is-authorized/

## `miniproto.client.Client.is_authorized()`

```python
is_authorized() -> bool
```

Return whether the stored key has a known account login.

This local check requires both the key and an account identity or a validated imported login. Use `get_me(refresh=True)` to check Telegram's current view.
