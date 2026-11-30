---
title: "miniproto.mtproto.codec.FutureSalt"
description: "A server salt valid during a specific time interval."
generated: true
editUrl: false
language: "python"
kind: "class"
qualified_name: "miniproto.mtproto.codec.FutureSalt"
source_path: "src/miniproto/mtproto/codec.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/mtproto/codec.py#L339"
aliases: ["miniproto.mtproto.FutureSalt"]
module: "miniproto.mtproto.codec"
---

## `miniproto.mtproto.codec.FutureSalt`

```python
FutureSalt(valid_since: int, valid_until: int, salt: int) -> None
```

A server salt valid during a specific time interval.

**Parameters:**

- **valid_since** (<code>int</code>) – First Unix timestamp at which this salt is valid.
- **valid_until** (<code>int</code>) – End of the validity interval in Unix seconds.
- **salt** (<code>int</code>) – 64-bit server salt.
