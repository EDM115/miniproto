---
title: "inputBotInlineResult"
description: "Telegram type inputBotInlineResult returning InputBotInlineResult."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "inputBotInlineResult"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x88bf9319"
---

## Signature

```tl
inputBotInlineResult#88bf9319 flags:# id:string type:string title:flags.1?string description:flags.2?string url:flags.3?string thumb:flags.4?InputWebDocument content:flags.5?InputWebDocument send_message:InputBotInlineMessage = InputBotInlineResult;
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
| url | flags.3?string | flags.3 | — |  |
| thumb | flags.4?InputWebDocument | flags.4 | — |  |
| content | flags.5?InputWebDocument | flags.5 | — |  |
| send_message | InputBotInlineMessage | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| title | 1 | Controlled by `flags`; present when this bit is set. |
| description | 2 | Controlled by `flags`; present when this bit is set. |
| url | 3 | Controlled by `flags`; present when this bit is set. |
| thumb | 4 | Controlled by `flags`; present when this bit is set. |
| content | 5 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import InputBotInlineResult
```

Public access: `miniproto.raw.types.InputBotInlineResult`.

## Result family

[`InputBotInlineResult`](/reference/telegram/types/results/input-bot-inline-result/)

## Relationships

- Result family: [`InputBotInlineResult`](/reference/telegram/types/results/input-bot-inline-result/)
- Related constructors: [`inputBotInlineResultDocument`](/reference/telegram/types/base/input-bot-inline-result-document/), [`inputBotInlineResultGame`](/reference/telegram/types/base/input-bot-inline-result-game/), [`inputBotInlineResultPhoto`](/reference/telegram/types/base/input-bot-inline-result-photo/)
- Accepted by: [`messages.savePreparedInlineMessage()`](/reference/telegram/functions/messages/save-prepared-inline-message/), [`messages.sendWebViewResultMessage()`](/reference/telegram/functions/messages/send-web-view-result-message/), [`messages.setBotGuestChatResult()`](/reference/telegram/functions/messages/set-bot-guest-chat-result/), [`messages.setInlineBotResults()`](/reference/telegram/functions/messages/set-inline-bot-results/)

[Schema sources](/reference/telegram/#provenance)
