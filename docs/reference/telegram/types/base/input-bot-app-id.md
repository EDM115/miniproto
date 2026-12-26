---
title: "inputBotAppID"
description: "Telegram type inputBotAppID returning InputBotApp."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "inputBotAppID"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0xa920bd7a"
---

## Signature

```tl
inputBotAppID#a920bd7a id:long access_hash:long = InputBotApp;
```

## Result type

`InputBotApp`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| id | long | — | — |  |
| access_hash | long | — | — |  |

## Python binding

```python
from miniproto.raw.types import InputBotAppID
```

Public access: `miniproto.raw.types.InputBotAppID`.

## Result family

[`InputBotApp`](/reference/telegram/types/results/input-bot-app/)

## Relationships

- Result family: [`InputBotApp`](/reference/telegram/types/results/input-bot-app/)
- Related constructors: [`inputBotAppShortName`](/reference/telegram/types/base/input-bot-app-short-name/)
- Accepted by: [`messages.getBotApp()`](/reference/telegram/functions/messages/get-bot-app/), [`messages.requestAppWebView()`](/reference/telegram/functions/messages/request-app-web-view/)

[Schema sources](/reference/telegram/#provenance)
