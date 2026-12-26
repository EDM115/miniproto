---
title: "miniproto.mtproto.codec.UnencryptedMessage"
description: "Unencrypted MTProto envelope carrying a message ID and raw body."
generated: true
editUrl: false
language: "python"
kind: "class"
qualified_name: "miniproto.mtproto.codec.UnencryptedMessage"
source_path: "src/miniproto/mtproto/codec.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/mtproto/codec.py#L123"
aliases: ["miniproto.mtproto.UnencryptedMessage"]
module: "miniproto.mtproto.codec"
---

## `miniproto.mtproto.codec.UnencryptedMessage`

```python
UnencryptedMessage(msg_id: int, body: ByteBuffer) -> None
```

Unencrypted MTProto envelope carrying a message ID and raw body.

**Attributes:**

- **msg_id** (<code>int</code>) – MTProto message ID.
- **body** (<code>ByteBuffer</code>) – Raw unencrypted message-body view.
