# miniproto.mtproto.quick_ack.quick_ack_token()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/mtproto/quick_ack/quick-ack-token/

## `miniproto.mtproto.quick_ack.quick_ack_token()`

```python
quick_ack_token(auth_key: bytes, encrypted_packet: bytes) -> int
```

Derive Telegram's high-bit-set quick-ACK token for an encrypted packet.

**Parameters:**

- **auth_key** (<code>bytes</code>) – MTProto authorization key used for the packet.
- **encrypted_packet** (<code>bytes</code>) – Complete encrypted MTProto packet bytes.

**Returns:**

- <code>int</code> – The 32-bit quick-ACK token computed by the available native or fallback codec.

**Raises:**

- <code>ValueError</code> – The selected native or fallback codec rejects the authorization key or packet framing.
