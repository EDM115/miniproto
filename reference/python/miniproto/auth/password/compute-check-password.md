# miniproto.auth.password.compute_check_password()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/auth/password/compute-check-password/

## `miniproto.auth.password.compute_check_password()`

```python
compute_check_password(password: str, password_state: types.AccountPassword) -> types.InputCheckPasswordEmpty | types.InputCheckPasswordSRP
```

Build the request payload required to verify an account password.

**Parameters:**

- **password** (<code>str</code>) – Plain-text password supplied by the caller; it is only used to derive the proof.
- **password_state** (<code>AccountPassword</code>) – Current Telegram password configuration and SRP parameters.

**Returns:**

- <code>InputCheckPasswordEmpty | InputCheckPasswordSRP</code> – An empty password check when no password is configured, otherwise a freshly randomized SRP proof.

**Raises:**

- <code>ValueError</code> – If Telegram supplies unsupported, incomplete or cryptographically invalid SRP parameters.
