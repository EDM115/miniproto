---
title: "joinChatBotResultQueued"
description: "Telegram type joinChatBotResultQueued returning JoinChatBotResult."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "joinChatBotResultQueued"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x98a3a840"
---

## Signature

```tl
joinChatBotResultQueued#98a3a840 = JoinChatBotResult;
```

## Result type

`JoinChatBotResult`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| — | — | — | — | This declaration has no parameters. |

## Python binding

```python
from miniproto.raw.types import JoinChatBotResultQueued
```

Public access: `miniproto.raw.types.JoinChatBotResultQueued`.

## Result family

[`JoinChatBotResult`](/reference/telegram/types/results/join-chat-bot-result/)

## Relationships

- Result family: [`JoinChatBotResult`](/reference/telegram/types/results/join-chat-bot-result/)
- Related constructors: [`joinChatBotResultApproved`](/reference/telegram/types/base/join-chat-bot-result-approved/), [`joinChatBotResultDeclined`](/reference/telegram/types/base/join-chat-bot-result-declined/), [`joinChatBotResultWebView`](/reference/telegram/types/base/join-chat-bot-result-web-view/)
- Accepted by: [`bots.setJoinChatResults()`](/reference/telegram/functions/bots/set-join-chat-results/), [`updateJoinChatWebViewDecision`](/reference/telegram/types/base/update-join-chat-web-view-decision/)

[Schema sources](/reference/telegram/#provenance)
