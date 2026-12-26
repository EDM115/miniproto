---
title: "inputBotInlineMessageID"
description: "Telegram type inputBotInlineMessageID returning InputBotInlineMessageID."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "inputBotInlineMessageID"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x890c3d89"
---

## Signature

```tl
inputBotInlineMessageID#890c3d89 dc_id:int id:long access_hash:long = InputBotInlineMessageID;
```

## Result type

`InputBotInlineMessageID`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| dc_id | int | — | — |  |
| id | long | — | — |  |
| access_hash | long | — | — |  |

## Python binding

```python
from miniproto.raw.types import InputBotInlineMessageID
```

Public access: `miniproto.raw.types.InputBotInlineMessageID`.

## Result family

[`InputBotInlineMessageID`](/reference/telegram/types/results/input-bot-inline-message-id/)

## Relationships

- Result family: [`InputBotInlineMessageID`](/reference/telegram/types/results/input-bot-inline-message-id/)
- Related constructors: [`inputBotInlineMessageID64`](/reference/telegram/types/base/input-bot-inline-message-id64/)
- Accepted by: [`messages.editInlineBotMessage()`](/reference/telegram/functions/messages/edit-inline-bot-message/), [`messages.editInlineBotMessageWidgetData()`](/reference/telegram/functions/messages/edit-inline-bot-message-widget-data/), [`messages.getInlineGameHighScores()`](/reference/telegram/functions/messages/get-inline-game-high-scores/), [`messages.setInlineGameScore()`](/reference/telegram/functions/messages/set-inline-game-score/), [`updateBotInlineSend`](/reference/telegram/types/base/update-bot-inline-send/), [`updateInlineBotCallbackQuery`](/reference/telegram/types/base/update-inline-bot-callback-query/), [`updateInlineBotWidgetQuery`](/reference/telegram/types/base/update-inline-bot-widget-query/), [`webViewMessageSent`](/reference/telegram/types/base/web-view-message-sent/)
- Returned by: [`messages.setBotGuestChatResult()`](/reference/telegram/functions/messages/set-bot-guest-chat-result/)

[Schema sources](/reference/telegram/#provenance)
