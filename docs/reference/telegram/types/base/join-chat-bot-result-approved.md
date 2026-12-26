---
title: "joinChatBotResultApproved"
description: "Telegram type joinChatBotResultApproved returning JoinChatBotResult."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "joinChatBotResultApproved"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0xae152a69"
---

## Signature

```tl
joinChatBotResultApproved#ae152a69 = JoinChatBotResult;
```

## Result type

`JoinChatBotResult`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| — | — | — | — | This declaration has no parameters. |

## Python binding

```python
from miniproto.raw.types import JoinChatBotResultApproved
```

Public access: `miniproto.raw.types.JoinChatBotResultApproved`.

## Result family

[`JoinChatBotResult`](/reference/telegram/types/results/join-chat-bot-result/)

## Relationships

- Result family: [`JoinChatBotResult`](/reference/telegram/types/results/join-chat-bot-result/)
- Related constructors: [`joinChatBotResultDeclined`](/reference/telegram/types/base/join-chat-bot-result-declined/), [`joinChatBotResultQueued`](/reference/telegram/types/base/join-chat-bot-result-queued/), [`joinChatBotResultWebView`](/reference/telegram/types/base/join-chat-bot-result-web-view/)
- Accepted by: [`bots.setJoinChatResults()`](/reference/telegram/functions/bots/set-join-chat-results/), [`updateJoinChatWebViewDecision`](/reference/telegram/types/base/update-join-chat-web-view-decision/)

[Schema sources](/reference/telegram/#provenance)
