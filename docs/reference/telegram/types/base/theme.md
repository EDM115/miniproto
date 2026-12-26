---
title: "theme"
description: "Telegram type theme returning Theme."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "theme"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0xa00e67d6"
---

## Signature

```tl
theme#a00e67d6 flags:# creator:flags.0?true default:flags.1?true for_chat:flags.5?true id:long access_hash:long slug:string title:string document:flags.2?Document settings:flags.3?Vector<ThemeSettings> emoticon:flags.6?string installs_count:flags.4?int = Theme;
```

## Result type

`Theme`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| creator | flags.0?true | flags.0 | — |  |
| default | flags.1?true | flags.1 | — |  |
| for_chat | flags.5?true | flags.5 | — |  |
| id | long | — | — |  |
| access_hash | long | — | — |  |
| slug | string | — | — |  |
| title | string | — | — |  |
| document | flags.2?Document | flags.2 | — |  |
| settings | flags.3?Vector<ThemeSettings> | flags.3 | — |  |
| emoticon | flags.6?string | flags.6 | — |  |
| installs_count | flags.4?int | flags.4 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| creator | 0 | Controlled by `flags`; present when this bit is set. |
| default | 1 | Controlled by `flags`; present when this bit is set. |
| for_chat | 5 | Controlled by `flags`; present when this bit is set. |
| document | 2 | Controlled by `flags`; present when this bit is set. |
| settings | 3 | Controlled by `flags`; present when this bit is set. |
| emoticon | 6 | Controlled by `flags`; present when this bit is set. |
| installs_count | 4 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import Theme
```

Public access: `miniproto.raw.types.Theme`.

## Result family

[`Theme`](/reference/telegram/types/results/theme/)

## Relationships

- Result family: [`Theme`](/reference/telegram/types/results/theme/)
- Accepted by: [`account.themes`](/reference/telegram/types/account/themes/), [`updateTheme`](/reference/telegram/types/base/update-theme/)
- Returned by: [`account.createTheme()`](/reference/telegram/functions/account/create-theme/), [`account.getTheme()`](/reference/telegram/functions/account/get-theme/), [`account.updateTheme()`](/reference/telegram/functions/account/update-theme/)

[Schema sources](/reference/telegram/#provenance)
