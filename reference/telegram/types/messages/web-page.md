# messages.webPage

Source: https://edm115.github.io/miniproto/reference/telegram/types/messages/web-page/

## Signature

```tl
messages.webPage#fd5e12bd webpage:WebPage chats:Vector<Chat> users:Vector<User> = messages.WebPage;
```

## Result type

`messages.WebPage`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| webpage | WebPage | — | — |  |
| chats | Vector<Chat> | — | — |  |
| users | Vector<User> | — | — |  |

## Python binding

```python
from miniproto.raw.types import MessagesWebPage
```

Public access: `miniproto.raw.types.MessagesWebPage`.

## Result family

[`messages.WebPage`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-web-page.md)

## Relationships

- Result family: [`messages.WebPage`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-web-page.md)
- Returned by: [`messages.getWebPage()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-web-page.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
