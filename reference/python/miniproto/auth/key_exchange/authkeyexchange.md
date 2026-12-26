# miniproto.auth.key_exchange.AuthKeyExchange

Source: https://edm115.github.io/miniproto/reference/python/miniproto/auth/key_exchange/authkeyexchange/

## `miniproto.auth.key_exchange.AuthKeyExchange`

```python
AuthKeyExchange(transport: AuthKeyTransport, *, dc_id: int, rsa_keys: tuple[RSAKey, ...], test_mode: bool = False, media_only: bool = False, random_bytes: Callable[[int], bytes] | None = None) -> None
```

Perform Telegram's RSA- and DH-protected MTProto authorization handshake.

**Parameters:**

- **transport** (<code>[AuthKeyTransport](https://edm115.github.io/miniproto/reference/python/miniproto/auth/key_exchange/authkeytransport.md)</code>) – Unencrypted transport connected to the selected data center.
- **dc_id** (<code>int</code>) – Logical Telegram DC identifier to authorize.
- **rsa_keys** (<code>tuple[[RSAKey](https://edm115.github.io/miniproto/reference/python/miniproto/auth/key_exchange/rsakey.md), ...]</code>) – Trusted Telegram RSA public keys for the selected environment.
- **test_mode** (<code>bool</code>) – Apply Telegram's test-DC offset before encoding the endpoint's wire role.
- **media_only** (<code>bool</code>) – Encode a media endpoint's wire DC ID negatively, excluding CDN endpoints.
- **random_bytes** (<code>Callable[[int], bytes] | None</code>) – Cryptographically secure random-byte source; defaults to :func:`os.urandom`.

Validate trusted keys and initialize exchange-specific dependencies.

**Parameters:**

- **transport** (<code>[AuthKeyTransport](https://edm115.github.io/miniproto/reference/python/miniproto/auth/key_exchange/authkeytransport.md)</code>) – Connected capability used to send unencrypted handshake requests.
- **dc_id** (<code>int</code>) – Logical Telegram data-center ID to authorize.
- **rsa_keys** (<code>tuple[[RSAKey](https://edm115.github.io/miniproto/reference/python/miniproto/auth/key_exchange/rsakey.md), ...]</code>) – Trusted public keys eligible for server fingerprint selection.
- **test_mode** (<code>bool</code>) – Apply Telegram's test-DC offset before encoding the endpoint's wire role.
- **media_only** (<code>bool</code>) – Whether the selected endpoint is media-only and not a CDN.
- **random_bytes** (<code>Callable[[int], bytes] | None</code>) – Optional secure random-byte source; defaults to :func:`os.urandom`.

**Raises:**

- <code>ValueError</code> – If no trusted Telegram RSA key was supplied.

## Public members

- [`create_auth_key()`](https://edm115.github.io/miniproto/reference/python/miniproto/auth/key_exchange/authkeyexchange/create-auth-key.md) — Execute one complete Telegram authorization-key exchange.
