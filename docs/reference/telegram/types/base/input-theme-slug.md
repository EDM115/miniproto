---
title: "inputThemeSlug"
description: "Telegram type inputThemeSlug returning InputTheme."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "inputThemeSlug"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0xf5890df1"
---

## Signature

```tl
inputThemeSlug#f5890df1 slug:string = InputTheme;
```

## Result type

`InputTheme`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| slug | string | — | — |  |

## Python binding

```python
from miniproto.raw.types import InputThemeSlug
```

Public access: `miniproto.raw.types.InputThemeSlug`.

## Result family

[`InputTheme`](/reference/telegram/types/results/input-theme/)

## Relationships

- Result family: [`InputTheme`](/reference/telegram/types/results/input-theme/)
- Related constructors: [`inputTheme`](/reference/telegram/types/base/input-theme/)
- Accepted by: [`account.getTheme()`](/reference/telegram/functions/account/get-theme/), [`account.installTheme()`](/reference/telegram/functions/account/install-theme/), [`account.saveTheme()`](/reference/telegram/functions/account/save-theme/), [`account.updateTheme()`](/reference/telegram/functions/account/update-theme/)

[Schema sources](/reference/telegram/#provenance)
