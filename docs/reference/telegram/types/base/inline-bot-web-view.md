---
title: "inlineBotWebView"
description: "Telegram type inlineBotWebView returning InlineBotWebView."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "inlineBotWebView"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0xb57295d5"
---

## Signature

```tl
inlineBotWebView#b57295d5 text:string url:string = InlineBotWebView;
```

## Result type

`InlineBotWebView`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| text | string | — | — |  |
| url | string | — | — |  |

## Python binding

```python
from miniproto.raw.types import InlineBotWebView
```

Public access: `miniproto.raw.types.InlineBotWebView`.

## Result family

[`InlineBotWebView`](/reference/telegram/types/results/inline-bot-web-view/)

## Relationships

- Result family: [`InlineBotWebView`](/reference/telegram/types/results/inline-bot-web-view/)
- Accepted by: [`messages.setInlineBotResults()`](/reference/telegram/functions/messages/set-inline-bot-results/), [`messages.botResults`](/reference/telegram/types/messages/bot-results/)

[Schema sources](/reference/telegram/#provenance)
