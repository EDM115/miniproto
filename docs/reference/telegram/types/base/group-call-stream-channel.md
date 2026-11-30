---
title: "groupCallStreamChannel"
description: "Telegram type groupCallStreamChannel returning GroupCallStreamChannel."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "groupCallStreamChannel"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x80eb48af"
---

## Signature

```tl
groupCallStreamChannel#80eb48af channel:int scale:int last_timestamp_ms:long = GroupCallStreamChannel;
```

## Result type

`GroupCallStreamChannel`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| channel | int | — | — |  |
| scale | int | — | — |  |
| last_timestamp_ms | long | — | — |  |

## Python binding

```python
from miniproto.raw.types import GroupCallStreamChannel
```

Public access: `miniproto.raw.types.GroupCallStreamChannel`.

## Result family

[`GroupCallStreamChannel`](/reference/telegram/types/results/group-call-stream-channel/)

## Relationships

- Result family: [`GroupCallStreamChannel`](/reference/telegram/types/results/group-call-stream-channel/)
- Accepted by: [`phone.groupCallStreamChannels`](/reference/telegram/types/phone/group-call-stream-channels/)

[Schema sources](/reference/telegram/#provenance)
