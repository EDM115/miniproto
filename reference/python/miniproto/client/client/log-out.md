# miniproto.client.Client.log_out()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/client/client/log-out/

## `miniproto.client.Client.log_out()`

```python
log_out() -> None
```

End this Telegram authorization and discard login-scoped state, retaining future authentication tokens.

This operation invalidates the signed-in session. Use `disconnect` to close connections while retaining the login.
