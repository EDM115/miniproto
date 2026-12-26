# miniproto.client.Client.sign_in_phone()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/client/client/sign-in-phone/

## `miniproto.client.Client.sign_in_phone()`

```python
sign_in_phone(phone: str, code_callback: Callable[[], Awaitable[str] | str], password_callback: Callable[[], Awaitable[str] | str] | None = None) -> object
```

Authorize a user account with a phone code and optional two-step password callback.

**Parameters:**

- **phone** (<code>str</code>) – Phone number accepted by Telegram.
- **code_callback** (<code>Callable[[], Awaitable[str] | str]</code>) – Callable returning or awaiting the verification code.
- **password_callback** (<code>Callable[[], Awaitable[str] | str] | None</code>) – Optional callable returning or awaiting the two-step verification password.

**Returns:**

- <code>object</code> – Telegram's authorization result.

<details class="security" open markdown="1">
<summary>Security</summary>

Callbacks are invoked only by the authorization service; avoid logging their returned credentials.

</details>
