# miniproto.auth.bootstrap.telegram_rsa_public_keys()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/auth/bootstrap/telegram-rsa-public-keys/

## `miniproto.auth.bootstrap.telegram_rsa_public_keys()`

```python
telegram_rsa_public_keys(*, test_mode: bool) -> tuple[RSAKey, ...]
```

Return Telegram's trusted RSA public keys for the selected environment.

**Parameters:**

- **test_mode** (<code>bool</code>) – Select Telegram's test-server keys instead of production keys.

**Returns:**

- <code>tuple[[RSAKey](https://edm115.github.io/miniproto/reference/python/miniproto/auth/key_exchange/rsakey.md), ...]</code> – Parsed public keys whose fingerprints may be advertised by Telegram.
