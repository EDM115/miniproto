---
title: "inputWallPaperSlug"
description: "Telegram type inputWallPaperSlug returning InputWallPaper."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "inputWallPaperSlug"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x72091c80"
---

## Signature

```tl
inputWallPaperSlug#72091c80 slug:string = InputWallPaper;
```

## Result type

`InputWallPaper`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| slug | string | — | — |  |

## Python binding

```python
from miniproto.raw.types import InputWallPaperSlug
```

Public access: `miniproto.raw.types.InputWallPaperSlug`.

## Result family

[`InputWallPaper`](/reference/telegram/types/results/input-wall-paper/)

## Relationships

- Result family: [`InputWallPaper`](/reference/telegram/types/results/input-wall-paper/)
- Related constructors: [`inputWallPaper`](/reference/telegram/types/base/input-wall-paper/), [`inputWallPaperNoFile`](/reference/telegram/types/base/input-wall-paper-no-file/)
- Accepted by: [`account.getMultiWallPapers()`](/reference/telegram/functions/account/get-multi-wall-papers/), [`account.getWallPaper()`](/reference/telegram/functions/account/get-wall-paper/), [`account.installWallPaper()`](/reference/telegram/functions/account/install-wall-paper/), [`account.saveWallPaper()`](/reference/telegram/functions/account/save-wall-paper/), [`messages.setChatWallPaper()`](/reference/telegram/functions/messages/set-chat-wall-paper/), [`inputThemeSettings`](/reference/telegram/types/base/input-theme-settings/)

[Schema sources](/reference/telegram/#provenance)
