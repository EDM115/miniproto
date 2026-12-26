---
title: "miniproto.mtproto.codec.GzipPacked"
description: "MTProto ``gzip_packed`` service body holding compressed message bytes."
generated: true
editUrl: false
language: "python"
kind: "class"
qualified_name: "miniproto.mtproto.codec.GzipPacked"
source_path: "src/miniproto/mtproto/codec.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/mtproto/codec.py#L219"
aliases: ["miniproto.mtproto.GzipPacked"]
module: "miniproto.mtproto.codec"
---

## `miniproto.mtproto.codec.GzipPacked`

```python
GzipPacked(packed_data: ByteBuffer) -> None
```

MTProto `gzip_packed` service body holding compressed message bytes.

**Attributes:**

- **packed_data** (<code>ByteBuffer</code>) – Gzip-compressed message-body bytes.

## Public members

- [`unpack()`](/reference/python/miniproto/mtproto/codec/gzippacked/unpack/) — Decompress valid gzip members under input, output and member bounds.
