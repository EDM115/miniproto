---
title: "joinChatBotResultDeclined"
description: "Telegram type joinChatBotResultDeclined returning JoinChatBotResult."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "joinChatBotResultDeclined"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x0efa0194"
---

## Signature

```tl
joinChatBotResultDeclined#0efa0194 = JoinChatBotResult;
```

## Result type

`JoinChatBotResult`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| — | — | — | — | This declaration has no parameters. |

## Python binding

```python
from miniproto.raw.types import JoinChatBotResultDeclined
```

Public access: `miniproto.raw.types.JoinChatBotResultDeclined`.

## Result family

[`JoinChatBotResult`](/reference/telegram/types/results/join-chat-bot-result/)

## Relationships

- Result family: [`JoinChatBotResult`](/reference/telegram/types/results/join-chat-bot-result/)
- Related constructors: [`joinChatBotResultApproved`](/reference/telegram/types/base/join-chat-bot-result-approved/), [`joinChatBotResultQueued`](/reference/telegram/types/base/join-chat-bot-result-queued/), [`joinChatBotResultWebView`](/reference/telegram/types/base/join-chat-bot-result-web-view/)
- Accepted by: [`bots.setJoinChatResults()`](/reference/telegram/functions/bots/set-join-chat-results/), [`updateJoinChatWebViewDecision`](/reference/telegram/types/base/update-join-chat-web-view-decision/)

[Schema sources](/reference/telegram/#provenance)
