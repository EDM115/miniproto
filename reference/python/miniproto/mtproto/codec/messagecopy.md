# miniproto.mtproto.codec.MessageCopy

Source: https://edm115.github.io/miniproto/reference/python/miniproto/mtproto/codec/messagecopy/

## `miniproto.mtproto.codec.MessageCopy`

```python
MessageCopy(orig_message: MessageContainerItem) -> None
```

MTProto `msg_copy` wrapper for a retransmission under a fresh message ID.

**Attributes:**

- **orig_message** (<code>[MessageContainerItem](https://edm115.github.io/miniproto/reference/python/miniproto/mtproto/codec/messagecontaineritem.md)</code>) – Boxed original message with its own ID, sequence number and body.
