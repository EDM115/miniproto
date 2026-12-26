---
title: "inputBotAppShortName"
description: "Telegram type inputBotAppShortName returning InputBotApp."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "inputBotAppShortName"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x908c0407"
---

## Signature

```tl
inputBotAppShortName#908c0407 bot_id:InputUser short_name:string = InputBotApp;
```

## Result type

`InputBotApp`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| bot_id | InputUser | — | — |  |
| short_name | string | — | — |  |

## Python binding

```python
from miniproto.raw.types import InputBotAppShortName
```

Public access: `miniproto.raw.types.InputBotAppShortName`.

## Result family

[`InputBotApp`](/reference/telegram/types/results/input-bot-app/)

## Relationships

- Result family: [`InputBotApp`](/reference/telegram/types/results/input-bot-app/)
- Related constructors: [`inputBotAppID`](/reference/telegram/types/base/input-bot-app-id/)
- Accepted by: [`messages.getBotApp()`](/reference/telegram/functions/messages/get-bot-app/), [`messages.requestAppWebView()`](/reference/telegram/functions/messages/request-app-web-view/)

[Schema sources](/reference/telegram/#provenance)
