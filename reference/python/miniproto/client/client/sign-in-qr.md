# miniproto.client.Client.sign_in_qr()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/client/client/sign-in-qr/

## `miniproto.client.Client.sign_in_qr()`

```python
sign_in_qr(on_token: Callable[[str, int], Awaitable[None] | None], *, except_ids: Iterable[int] = (), password_callback: Callable[[], Awaitable[str] | str] | None = None, timeout: float | None = None) -> types.AuthAuthorization
```

Show rotating login tokens until a signed-in device approves this client.

**Parameters:**

- **on_token** (<code>Callable[[str, int], Awaitable[None] | None]</code>) – Callable receiving a private `tg://login` URL and its expiry in Unix seconds. Display it as a QR code locally. Never log the URL or send it to an external QR service.
- **except_ids** (<code>Iterable[int]</code>) – Account IDs that the authorizing device should exclude.
- **password_callback** (<code>Callable[[], Awaitable[str] | str] | None</code>) – Optional two-step verification password provider.
- **timeout** (<code>float | None</code>) – Optional overall deadline in seconds, including token refresh and approval.

**Returns:**

- <code>AuthAuthorization</code> – The stored authorization once Telegram confirms the login.

**Raises:**

- <code>TimeoutError</code> – The caller's deadline elapsed.
- <code>[PasswordRequired](https://edm115.github.io/miniproto/reference/python/miniproto/errors/passwordrequired.md)</code> – Two-step verification is required and no provider was supplied.
- <code>[RpcError](https://edm115.github.io/miniproto/reference/python/miniproto/errors/rpcerror.md)</code> – Telegram rejected the operation or returned an unexpected challenge.
