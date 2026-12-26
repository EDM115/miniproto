---
title: "inputBusinessAwayMessage"
description: "Telegram type inputBusinessAwayMessage returning InputBusinessAwayMessage."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "inputBusinessAwayMessage"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x832175e0"
---

## Signature

```tl
inputBusinessAwayMessage#832175e0 flags:# offline_only:flags.0?true shortcut_id:int schedule:BusinessAwayMessageSchedule recipients:InputBusinessRecipients = InputBusinessAwayMessage;
```

## Result type

`InputBusinessAwayMessage`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| offline_only | flags.0?true | flags.0 | — |  |
| shortcut_id | int | — | — |  |
| schedule | BusinessAwayMessageSchedule | — | — |  |
| recipients | InputBusinessRecipients | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| offline_only | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import InputBusinessAwayMessage
```

Public access: `miniproto.raw.types.InputBusinessAwayMessage`.

## Result family

[`InputBusinessAwayMessage`](/reference/telegram/types/results/input-business-away-message/)

## Relationships

- Result family: [`InputBusinessAwayMessage`](/reference/telegram/types/results/input-business-away-message/)
- Accepted by: [`account.updateBusinessAwayMessage()`](/reference/telegram/functions/account/update-business-away-message/)

[Schema sources](/reference/telegram/#provenance)
