---
title: "inputTheme"
description: "Telegram type inputTheme returning InputTheme."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "inputTheme"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x3c5693e9"
---

## Signature

```tl
inputTheme#3c5693e9 id:long access_hash:long = InputTheme;
```

## Result type

`InputTheme`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| id | long | — | — |  |
| access_hash | long | — | — |  |

## Python binding

```python
from miniproto.raw.types import InputTheme
```

Public access: `miniproto.raw.types.InputTheme`.

## Result family

[`InputTheme`](/reference/telegram/types/results/input-theme/)

## Relationships

- Result family: [`InputTheme`](/reference/telegram/types/results/input-theme/)
- Related constructors: [`inputThemeSlug`](/reference/telegram/types/base/input-theme-slug/)
- Accepted by: [`account.getTheme()`](/reference/telegram/functions/account/get-theme/), [`account.installTheme()`](/reference/telegram/functions/account/install-theme/), [`account.saveTheme()`](/reference/telegram/functions/account/save-theme/), [`account.updateTheme()`](/reference/telegram/functions/account/update-theme/)

[Schema sources](/reference/telegram/#provenance)
