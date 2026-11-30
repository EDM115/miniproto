---
title: "businessAwayMessage"
description: "Telegram type businessAwayMessage returning BusinessAwayMessage."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "businessAwayMessage"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0xef156a5c"
---

## Signature

```tl
businessAwayMessage#ef156a5c flags:# offline_only:flags.0?true shortcut_id:int schedule:BusinessAwayMessageSchedule recipients:BusinessRecipients = BusinessAwayMessage;
```

## Result type

`BusinessAwayMessage`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| offline_only | flags.0?true | flags.0 | — |  |
| shortcut_id | int | — | — |  |
| schedule | BusinessAwayMessageSchedule | — | — |  |
| recipients | BusinessRecipients | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| offline_only | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import BusinessAwayMessage
```

Public access: `miniproto.raw.types.BusinessAwayMessage`.

## Result family

[`BusinessAwayMessage`](/reference/telegram/types/results/business-away-message/)

## Relationships

- Result family: [`BusinessAwayMessage`](/reference/telegram/types/results/business-away-message/)
- Accepted by: [`userFull`](/reference/telegram/types/base/user-full/)

[Schema sources](/reference/telegram/#provenance)
