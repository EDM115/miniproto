---
title: "messages.webPage"
description: "Telegram type messages.webPage returning messages.WebPage."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "messages.webPage"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
layer: 238
schema_source: "tdlib"
constructor_id: "0xfd5e12bd"
---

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

[`messages.WebPage`](/reference/telegram/types/results/messages-web-page/)

## Relationships

- Result family: [`messages.WebPage`](/reference/telegram/types/results/messages-web-page/)
- Returned by: [`messages.getWebPage()`](/reference/telegram/functions/messages/get-web-page/)

[Schema sources](/reference/telegram/#provenance)
