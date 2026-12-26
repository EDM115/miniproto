---
title: "inputBotInlineResultDocument"
description: "Telegram type inputBotInlineResultDocument returning InputBotInlineResult."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "inputBotInlineResultDocument"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0xfff8fdc4"
---

## Signature

```tl
inputBotInlineResultDocument#fff8fdc4 flags:# id:string type:string title:flags.1?string description:flags.2?string document:InputDocument send_message:InputBotInlineMessage = InputBotInlineResult;
```

## Result type

`InputBotInlineResult`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| id | string | — | — |  |
| type | string | — | — |  |
| title | flags.1?string | flags.1 | — |  |
| description | flags.2?string | flags.2 | — |  |
| document | InputDocument | — | — |  |
| send_message | InputBotInlineMessage | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| title | 1 | Controlled by `flags`; present when this bit is set. |
| description | 2 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import InputBotInlineResultDocument
```

Public access: `miniproto.raw.types.InputBotInlineResultDocument`.

## Result family

[`InputBotInlineResult`](/reference/telegram/types/results/input-bot-inline-result/)

## Relationships

- Result family: [`InputBotInlineResult`](/reference/telegram/types/results/input-bot-inline-result/)
- Related constructors: [`inputBotInlineResult`](/reference/telegram/types/base/input-bot-inline-result/), [`inputBotInlineResultGame`](/reference/telegram/types/base/input-bot-inline-result-game/), [`inputBotInlineResultPhoto`](/reference/telegram/types/base/input-bot-inline-result-photo/)
- Accepted by: [`messages.savePreparedInlineMessage()`](/reference/telegram/functions/messages/save-prepared-inline-message/), [`messages.sendWebViewResultMessage()`](/reference/telegram/functions/messages/send-web-view-result-message/), [`messages.setBotGuestChatResult()`](/reference/telegram/functions/messages/set-bot-guest-chat-result/), [`messages.setInlineBotResults()`](/reference/telegram/functions/messages/set-inline-bot-results/)

[Schema sources](/reference/telegram/#provenance)
