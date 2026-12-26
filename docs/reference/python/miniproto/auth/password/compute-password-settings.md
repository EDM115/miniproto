---
title: "miniproto.auth.password.compute_password_settings"
description: "Prepare new 2FA settings for ``account.updatePasswordSettings`` or ``auth.recoverPassword``."
generated: true
editUrl: false
language: "python"
kind: "function"
qualified_name: "miniproto.auth.password.compute_password_settings"
source_path: "src/miniproto/auth/password.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/auth/password.py#L73"
aliases: ["miniproto.auth.compute_password_settings"]
module: "miniproto.auth.password"
---

## `miniproto.auth.password.compute_password_settings()`

```python
compute_password_settings(password: str, password_state: types.AccountPassword, *, hint: str = '', email: str | None = None, new_secure_settings: types.SecureSecretSettings | None = None) -> types.AccountPasswordInputSettings
```

Prepare new 2FA settings for `account.updatePasswordSettings` or `auth.recoverPassword`.

The caller must separately prove knowledge of the current password or supply a recovery code. This helper performs no network operations. Computing the verifier is CPU-intensive, use `asyncio.to_thread` in async code.

**Parameters:**

- **password** (<code>str</code>) – New password. An empty string explicitly prepares removal of the current password.
- **password_state** (<code>AccountPassword</code>) – A fresh `account.getPassword` result containing Telegram's new password algorithm.
- **hint** (<code>str</code>) – Hint sent to Telegram with a nonempty password.
- **email** (<code>str | None</code>) – Optional recovery email. Omitting it leaves the recovery email unchanged.
- **new_secure_settings** (<code>SecureSecretSettings | None</code>) – Telegram Passport secret re-encrypted for the new password, when applicable.

**Raises:**

- <code>ValueError</code> – If the new algorithm or DH group is invalid, or existing Passport data needs separate handling.
