---
title: "miniproto.mtproto.codec.MessageCopy"
description: "MTProto ``msg_copy`` wrapper for a retransmission under a fresh message ID."
generated: true
editUrl: false
language: "python"
kind: "class"
qualified_name: "miniproto.mtproto.codec.MessageCopy"
source_path: "src/miniproto/mtproto/codec.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/mtproto/codec.py#L208"
aliases: ["miniproto.mtproto.MessageCopy"]
module: "miniproto.mtproto.codec"
---

## `miniproto.mtproto.codec.MessageCopy`

```python
MessageCopy(orig_message: MessageContainerItem) -> None
```

MTProto `msg_copy` wrapper for a retransmission under a fresh message ID.

**Attributes:**

- **orig_message** (<code>[MessageContainerItem](/reference/python/miniproto/mtproto/codec/messagecontaineritem/)</code>) – Boxed original message with its own ID, sequence number and body.
