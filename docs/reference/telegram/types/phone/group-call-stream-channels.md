---
title: "phone.groupCallStreamChannels"
description: "Telegram type phone.groupCallStreamChannels returning phone.GroupCallStreamChannels."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "phone.groupCallStreamChannels"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "phone"
layer: 238
schema_source: "tdlib"
constructor_id: "0xd0e482b2"
---

## Signature

```tl
phone.groupCallStreamChannels#d0e482b2 channels:Vector<GroupCallStreamChannel> = phone.GroupCallStreamChannels;
```

## Result type

`phone.GroupCallStreamChannels`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| channels | Vector<GroupCallStreamChannel> | — | — |  |

## Python binding

```python
from miniproto.raw.types import PhoneGroupCallStreamChannels
```

Public access: `miniproto.raw.types.PhoneGroupCallStreamChannels`.

## Result family

[`phone.GroupCallStreamChannels`](/reference/telegram/types/results/phone-group-call-stream-channels/)

## Relationships

- Result family: [`phone.GroupCallStreamChannels`](/reference/telegram/types/results/phone-group-call-stream-channels/)
- Returned by: [`phone.getGroupCallStreamChannels()`](/reference/telegram/functions/phone/get-group-call-stream-channels/)

[Schema sources](/reference/telegram/#provenance)
