---
title: "inputWebDocument"
description: "Telegram type inputWebDocument returning InputWebDocument."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "inputWebDocument"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x9bed434d"
---

## Signature

```tl
inputWebDocument#9bed434d url:string size:int mime_type:string attributes:Vector<DocumentAttribute> = InputWebDocument;
```

## Result type

`InputWebDocument`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| url | string | — | — |  |
| size | int | — | — |  |
| mime_type | string | — | — |  |
| attributes | Vector<DocumentAttribute> | — | — |  |

## Python binding

```python
from miniproto.raw.types import InputWebDocument
```

Public access: `miniproto.raw.types.InputWebDocument`.

## Result family

[`InputWebDocument`](/reference/telegram/types/results/input-web-document/)

## Relationships

- Result family: [`InputWebDocument`](/reference/telegram/types/results/input-web-document/)
- Accepted by: [`inputBotInlineMessageMediaInvoice`](/reference/telegram/types/base/input-bot-inline-message-media-invoice/), [`inputBotInlineResult`](/reference/telegram/types/base/input-bot-inline-result/), [`inputMediaInvoice`](/reference/telegram/types/base/input-media-invoice/)

[Schema sources](/reference/telegram/#provenance)
