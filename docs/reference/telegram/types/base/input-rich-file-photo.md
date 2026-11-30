---
title: "inputRichFilePhoto"
description: "Telegram type inputRichFilePhoto returning InputRichFile."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "inputRichFilePhoto"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x9b00622b"
---

## Signature

```tl
inputRichFilePhoto#9b00622b id:string photo:InputPhoto = InputRichFile;
```

## Result type

`InputRichFile`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| id | string | — | — |  |
| photo | InputPhoto | — | — |  |

## Python binding

```python
from miniproto.raw.types import InputRichFilePhoto
```

Public access: `miniproto.raw.types.InputRichFilePhoto`.

## Result family

[`InputRichFile`](/reference/telegram/types/results/input-rich-file/)

## Relationships

- Result family: [`InputRichFile`](/reference/telegram/types/results/input-rich-file/)
- Related constructors: [`inputRichFileDocument`](/reference/telegram/types/base/input-rich-file-document/)
- Accepted by: [`inputRichMessageHTML`](/reference/telegram/types/base/input-rich-message-html/), [`inputRichMessageMarkdown`](/reference/telegram/types/base/input-rich-message-markdown/)

[Schema sources](/reference/telegram/#provenance)
