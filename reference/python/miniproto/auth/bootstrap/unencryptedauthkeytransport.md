# miniproto.auth.bootstrap.UnencryptedAuthKeyTransport

Source: https://edm115.github.io/miniproto/reference/python/miniproto/auth/bootstrap/unencryptedauthkeytransport/

## `miniproto.auth.bootstrap.UnencryptedAuthKeyTransport`

```python
UnencryptedAuthKeyTransport(endpoint: ConnectionEndpoint, config: ClientConfig) -> None
```

Exchange unencrypted MTProto authorization packets over one transport.

**Parameters:**

- **endpoint** (<code>[ConnectionEndpoint](https://edm115.github.io/miniproto/reference/python/miniproto/connection/transport/connectionendpoint.md)</code>) – Telegram data-center address to contact.
- **config** (<code>[ClientConfig](https://edm115.github.io/miniproto/reference/python/miniproto/config/clientconfig.md)</code>) – Client transport configuration used when opening the connection.

Store connection details and defer opening the transport until first use.

**Parameters:**

- **endpoint** (<code>[ConnectionEndpoint](https://edm115.github.io/miniproto/reference/python/miniproto/connection/transport/connectionendpoint.md)</code>) – Telegram data-center address to contact.
- **config** (<code>[ClientConfig](https://edm115.github.io/miniproto/reference/python/miniproto/config/clientconfig.md)</code>) – Transport configuration used to open the connection.

## Public members

- [`send_unencrypted()`](https://edm115.github.io/miniproto/reference/python/miniproto/auth/bootstrap/unencryptedauthkeytransport/send-unencrypted.md) — Send one unencrypted MTProto body and return its response body.
- [`close()`](https://edm115.github.io/miniproto/reference/python/miniproto/auth/bootstrap/unencryptedauthkeytransport/close.md) — Close any open transport and allow a later call to reconnect.
