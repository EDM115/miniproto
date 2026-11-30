---
title: "miniproto.mtproto.codec.MsgsAllInfo"
description: "Unsolicited status bytes for previously sent messages."
generated: true
editUrl: false
language: "python"
kind: "class"
qualified_name: "miniproto.mtproto.codec.MsgsAllInfo"
source_path: "src/miniproto/mtproto/codec.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/mtproto/codec.py#L326"
aliases: ["miniproto.mtproto.MsgsAllInfo"]
module: "miniproto.mtproto.codec"
---

## `miniproto.mtproto.codec.MsgsAllInfo`

```python
MsgsAllInfo(msg_ids: tuple[int, ...], info: bytes) -> None
```

Unsolicited status bytes for previously sent messages.

**Parameters:**

- **msg_ids** (<code>tuple[int, ...]</code>) – Message identifiers in peer-reported order.
- **info** (<code>bytes</code>) – One receipt status byte for each message.
