---
title: "webPageNotModified"
description: "Telegram type webPageNotModified returning WebPage."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "webPageNotModified"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x7311ca11"
---

## Signature

```tl
webPageNotModified#7311ca11 flags:# cached_page_views:flags.0?int = WebPage;
```

## Result type

`WebPage`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| cached_page_views | flags.0?int | flags.0 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| cached_page_views | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import WebPageNotModified
```

Public access: `miniproto.raw.types.WebPageNotModified`.

## Result family

[`WebPage`](/reference/telegram/types/results/web-page/)

## Relationships

- Result family: [`WebPage`](/reference/telegram/types/results/web-page/)
- Related constructors: [`webPage`](/reference/telegram/types/base/web-page/), [`webPageEmpty`](/reference/telegram/types/base/web-page-empty/), [`webPagePending`](/reference/telegram/types/base/web-page-pending/)
- Accepted by: [`messageMediaWebPage`](/reference/telegram/types/base/message-media-web-page/), [`messages.webPage`](/reference/telegram/types/messages/web-page/), [`updateChannelWebPage`](/reference/telegram/types/base/update-channel-web-page/), [`updateWebPage`](/reference/telegram/types/base/update-web-page/)

[Schema sources](/reference/telegram/#provenance)
