---
title: "miniproto.mtproto.codec.BadServerSalt"
description: "MTProto bad-message notice that additionally carries a replacement server salt."
generated: true
editUrl: false
language: "python"
kind: "class"
qualified_name: "miniproto.mtproto.codec.BadServerSalt"
source_path: "src/miniproto/mtproto/codec.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/mtproto/codec.py#L277"
aliases: ["miniproto.mtproto.BadServerSalt"]
module: "miniproto.mtproto.codec"
---

## `miniproto.mtproto.codec.BadServerSalt`

```python
BadServerSalt(bad_msg_id: int, bad_msg_seq_no: int, error_code: int, new_server_salt: int) -> None
```

MTProto bad-message notice that additionally carries a replacement server salt.

**Attributes:**

- **bad_msg_id** (<code>int</code>) – Rejected message ID.
- **bad_msg_seq_no** (<code>int</code>) – Rejected sequence number.
- **error_code** (<code>int</code>) – MTProto validation error code.
- **new_server_salt** (<code>int</code>) – Replacement 64-bit server salt.
