---
title: "readParticipantDate"
description: "Telegram type readParticipantDate returning ReadParticipantDate."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "readParticipantDate"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x4a4ff172"
---

## Signature

```tl
readParticipantDate#4a4ff172 user_id:long date:int = ReadParticipantDate;
```

## Result type

`ReadParticipantDate`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| user_id | long | — | — |  |
| date | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import ReadParticipantDate
```

Public access: `miniproto.raw.types.ReadParticipantDate`.

## Result family

[`ReadParticipantDate`](/reference/telegram/types/results/read-participant-date/)

## Relationships

- Result family: [`ReadParticipantDate`](/reference/telegram/types/results/read-participant-date/)
- Returned by: [`messages.getMessageReadParticipants()`](/reference/telegram/functions/messages/get-message-read-participants/)

[Schema sources](/reference/telegram/#provenance)
