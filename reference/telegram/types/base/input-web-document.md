# inputWebDocument

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/input-web-document/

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

[`InputWebDocument`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-web-document.md)

## Relationships

- Result family: [`InputWebDocument`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-web-document.md)
- Accepted by: [`inputBotInlineMessageMediaInvoice`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-bot-inline-message-media-invoice.md), [`inputBotInlineResult`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-bot-inline-result.md), [`inputMediaInvoice`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-media-invoice.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
