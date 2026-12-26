---
title: "account.themes"
description: "Telegram type account.themes returning account.Themes."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "account.themes"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "account"
layer: 238
schema_source: "tdlib"
constructor_id: "0x9a3d8c6d"
---

## Signature

```tl
account.themes#9a3d8c6d hash:long themes:Vector<Theme> = account.Themes;
```

## Result type

`account.Themes`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| hash | long | — | — |  |
| themes | Vector<Theme> | — | — |  |

## Python binding

```python
from miniproto.raw.types import AccountThemes
```

Public access: `miniproto.raw.types.AccountThemes`.

## Result family

[`account.Themes`](/reference/telegram/types/results/account-themes/)

## Relationships

- Result family: [`account.Themes`](/reference/telegram/types/results/account-themes/)
- Related constructors: [`account.themesNotModified`](/reference/telegram/types/account/themes-not-modified/)
- Returned by: [`account.getChatThemes()`](/reference/telegram/functions/account/get-chat-themes/), [`account.getThemes()`](/reference/telegram/functions/account/get-themes/)

[Schema sources](/reference/telegram/#provenance)
