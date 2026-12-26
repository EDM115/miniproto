# miniproto.mtproto.codec.decode_encrypted_message()

Source: https://edm115.github.io/miniproto/reference/python/miniproto/mtproto/codec/decode-encrypted-message/

## `miniproto.mtproto.codec.decode_encrypted_message()`

```python
decode_encrypted_message(auth_key: bytes, packet: ByteBuffer, *, client_to_server: bool = False) -> DecodedEncryptedMessage
```

Authenticate, decrypt and parse one MTProto encrypted envelope.

**Parameters:**

- **auth_key** (<code>bytes</code>) – 256-byte MTProto authorization key.
- **packet** (<code>ByteBuffer</code>) – Complete encrypted packet bytes.
- **client_to_server** (<code>bool</code>) – Direction used for message-key derivation; defaults to server-to-client.

**Returns:**

- <code>[DecodedEncryptedMessage](https://edm115.github.io/miniproto/reference/python/miniproto/mtproto/codec/decodedencryptedmessage.md)</code> – Decrypted envelope fields with body and padding views.

**Raises:**

- <code>ValueError</code> – If the selected backend rejects framing, key or integrity data.
- <code>[ProtocolValidationError](https://edm115.github.io/miniproto/reference/python/miniproto/errors/protocolvalidationerror.md)</code> – If the message ID has the wrong parity or an empty client timestamp fraction.

<details class="notes" open markdown="1">
<summary>Notes</summary>

The sender validates the active session, salt, clock and replay window before dispatch.

</details>
