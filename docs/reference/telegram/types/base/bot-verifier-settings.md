---
title: "botVerifierSettings"
description: "Telegram type botVerifierSettings returning BotVerifierSettings."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "botVerifierSettings"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0xa12aefff"
---

## Signature

```tl
botVerifierSettings#a12aefff flags:# can_modify_custom_description:flags.1?true icon:long company:string custom_description:flags.0?TextWithEntities = BotVerifierSettings;
```

## Result type

`BotVerifierSettings`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| can_modify_custom_description | flags.1?true | flags.1 | — |  |
| icon | long | — | — |  |
| company | string | — | — |  |
| custom_description | flags.0?TextWithEntities | flags.0 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| can_modify_custom_description | 1 | Controlled by `flags`; present when this bit is set. |
| custom_description | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import BotVerifierSettings
```

Public access: `miniproto.raw.types.BotVerifierSettings`.

## Result family

[`BotVerifierSettings`](/reference/telegram/types/results/bot-verifier-settings/)

## Relationships

- Result family: [`BotVerifierSettings`](/reference/telegram/types/results/bot-verifier-settings/)
- Accepted by: [`botInfo`](/reference/telegram/types/base/bot-info/)

[Schema sources](/reference/telegram/#provenance)
