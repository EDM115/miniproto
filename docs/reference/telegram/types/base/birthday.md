---
title: "birthday"
description: "Telegram type birthday returning Birthday."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "birthday"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x6c8e1e06"
---

## Signature

```tl
birthday#6c8e1e06 flags:# day:int month:int year:flags.0?int = Birthday;
```

## Result type

`Birthday`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| day | int | — | — |  |
| month | int | — | — |  |
| year | flags.0?int | flags.0 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| year | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import Birthday
```

Public access: `miniproto.raw.types.Birthday`.

## Result family

[`Birthday`](/reference/telegram/types/results/birthday/)

## Relationships

- Result family: [`Birthday`](/reference/telegram/types/results/birthday/)
- Accepted by: [`account.updateBirthday()`](/reference/telegram/functions/account/update-birthday/), [`users.suggestBirthday()`](/reference/telegram/functions/users/suggest-birthday/), [`contactBirthday`](/reference/telegram/types/base/contact-birthday/), [`messageActionSuggestBirthday`](/reference/telegram/types/base/message-action-suggest-birthday/), [`userFull`](/reference/telegram/types/base/user-full/)

[Schema sources](/reference/telegram/#provenance)
