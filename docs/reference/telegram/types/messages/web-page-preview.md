---
title: "messages.webPagePreview"
description: "Telegram type messages.webPagePreview returning messages.WebPagePreview."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "messages.webPagePreview"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
layer: 238
schema_source: "tdlib"
constructor_id: "0x8c9a88ac"
---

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

[`messages.WebPagePreview`](/reference/telegram/types/results/messages-web-page-preview/)

## Relationships

- Result family: [`messages.WebPagePreview`](/reference/telegram/types/results/messages-web-page-preview/)
- Returned by: [`messages.getWebPagePreview()`](/reference/telegram/functions/messages/get-web-page-preview/)

[Schema sources](/reference/telegram/#provenance)
