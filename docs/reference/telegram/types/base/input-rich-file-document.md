---
title: "inputRichFileDocument"
description: "Telegram type inputRichFileDocument returning InputRichFile."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "inputRichFileDocument"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x83281dbd"
---

## Signature

```tl
inputRichFileDocument#83281dbd id:string document:InputDocument = InputRichFile;
```

## Result type

`InputRichFile`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| id | string | — | — |  |
| document | InputDocument | — | — |  |

## Python binding

```python
from miniproto.raw.types import InputRichFileDocument
```

Public access: `miniproto.raw.types.InputRichFileDocument`.

## Result family

[`InputRichFile`](/reference/telegram/types/results/input-rich-file/)

## Relationships

- Result family: [`InputRichFile`](/reference/telegram/types/results/input-rich-file/)
- Related constructors: [`inputRichFilePhoto`](/reference/telegram/types/base/input-rich-file-photo/)
- Accepted by: [`inputRichMessageHTML`](/reference/telegram/types/base/input-rich-message-html/), [`inputRichMessageMarkdown`](/reference/telegram/types/base/input-rich-message-markdown/)

[Schema sources](/reference/telegram/#provenance)
