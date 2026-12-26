---
title: "inputBotInlineResultPhoto"
description: "Telegram type inputBotInlineResultPhoto returning InputBotInlineResult."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "inputBotInlineResultPhoto"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0xa8d864a7"
---

## Signature

```tl
inputBotInlineResultPhoto#a8d864a7 id:string type:string photo:InputPhoto send_message:InputBotInlineMessage = InputBotInlineResult;
```

## Result type

`InputBotInlineResult`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| id | string | — | — |  |
| type | string | — | — |  |
| photo | InputPhoto | — | — |  |
| send_message | InputBotInlineMessage | — | — |  |

## Python binding

```python
from miniproto.raw.types import InputBotInlineResultPhoto
```

Public access: `miniproto.raw.types.InputBotInlineResultPhoto`.

## Result family

[`InputBotInlineResult`](/reference/telegram/types/results/input-bot-inline-result/)

## Relationships

- Result family: [`InputBotInlineResult`](/reference/telegram/types/results/input-bot-inline-result/)
- Related constructors: [`inputBotInlineResult`](/reference/telegram/types/base/input-bot-inline-result/), [`inputBotInlineResultDocument`](/reference/telegram/types/base/input-bot-inline-result-document/), [`inputBotInlineResultGame`](/reference/telegram/types/base/input-bot-inline-result-game/)
- Accepted by: [`messages.savePreparedInlineMessage()`](/reference/telegram/functions/messages/save-prepared-inline-message/), [`messages.sendWebViewResultMessage()`](/reference/telegram/functions/messages/send-web-view-result-message/), [`messages.setBotGuestChatResult()`](/reference/telegram/functions/messages/set-bot-guest-chat-result/), [`messages.setInlineBotResults()`](/reference/telegram/functions/messages/set-inline-bot-results/)

[Schema sources](/reference/telegram/#provenance)
