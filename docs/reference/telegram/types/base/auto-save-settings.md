---
title: "autoSaveSettings"
description: "Telegram type autoSaveSettings returning AutoSaveSettings."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "autoSaveSettings"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0xc84834ce"
---

## Signature

```tl
autoSaveSettings#c84834ce flags:# photos:flags.0?true videos:flags.1?true video_max_size:flags.2?long = AutoSaveSettings;
```

## Result type

`AutoSaveSettings`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| photos | flags.0?true | flags.0 | — |  |
| videos | flags.1?true | flags.1 | — |  |
| video_max_size | flags.2?long | flags.2 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| photos | 0 | Controlled by `flags`; present when this bit is set. |
| videos | 1 | Controlled by `flags`; present when this bit is set. |
| video_max_size | 2 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import AutoSaveSettings
```

Public access: `miniproto.raw.types.AutoSaveSettings`.

## Result family

[`AutoSaveSettings`](/reference/telegram/types/results/auto-save-settings/)

## Relationships

- Result family: [`AutoSaveSettings`](/reference/telegram/types/results/auto-save-settings/)
- Accepted by: [`account.saveAutoSaveSettings()`](/reference/telegram/functions/account/save-auto-save-settings/), [`account.autoSaveSettings`](/reference/telegram/types/account/auto-save-settings/), [`autoSaveException`](/reference/telegram/types/base/auto-save-exception/)

[Schema sources](/reference/telegram/#provenance)
