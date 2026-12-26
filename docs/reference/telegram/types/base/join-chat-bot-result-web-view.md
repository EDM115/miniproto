---
title: "joinChatBotResultWebView"
description: "Telegram type joinChatBotResultWebView returning JoinChatBotResult."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "joinChatBotResultWebView"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0xd6e3b813"
---

## Signature

```tl
joinChatBotResultWebView#d6e3b813 url:string = JoinChatBotResult;
```

## Result type

`JoinChatBotResult`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| url | string | — | — |  |

## Python binding

```python
from miniproto.raw.types import JoinChatBotResultWebView
```

Public access: `miniproto.raw.types.JoinChatBotResultWebView`.

## Result family

[`JoinChatBotResult`](/reference/telegram/types/results/join-chat-bot-result/)

## Relationships

- Result family: [`JoinChatBotResult`](/reference/telegram/types/results/join-chat-bot-result/)
- Related constructors: [`joinChatBotResultApproved`](/reference/telegram/types/base/join-chat-bot-result-approved/), [`joinChatBotResultDeclined`](/reference/telegram/types/base/join-chat-bot-result-declined/), [`joinChatBotResultQueued`](/reference/telegram/types/base/join-chat-bot-result-queued/)
- Accepted by: [`bots.setJoinChatResults()`](/reference/telegram/functions/bots/set-join-chat-results/), [`updateJoinChatWebViewDecision`](/reference/telegram/types/base/update-join-chat-web-view-decision/)

[Schema sources](/reference/telegram/#provenance)
