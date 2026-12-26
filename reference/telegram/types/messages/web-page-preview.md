# messages.webPagePreview

Source: https://edm115.github.io/miniproto/reference/telegram/types/messages/web-page-preview/

## Signature

```tl
messages.webPagePreview#8c9a88ac media:MessageMedia chats:Vector<Chat> users:Vector<User> = messages.WebPagePreview;
```

## Result type

`messages.WebPagePreview`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| media | MessageMedia | — | — |  |
| chats | Vector<Chat> | — | — |  |
| users | Vector<User> | — | — |  |

## Python binding

```python
from miniproto.raw.types import MessagesWebPagePreview
```

Public access: `miniproto.raw.types.MessagesWebPagePreview`.

## Result family

[`messages.WebPagePreview`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-web-page-preview.md)

## Relationships

- Result family: [`messages.WebPagePreview`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-web-page-preview.md)
- Returned by: [`messages.getWebPagePreview()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-web-page-preview.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
