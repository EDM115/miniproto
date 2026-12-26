---
title: "messages.chatInviteJoinResultWebView"
description: "Telegram type messages.chatInviteJoinResultWebView returning messages.ChatInviteJoinResult."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "messages.chatInviteJoinResultWebView"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
layer: 238
schema_source: "tdlib"
constructor_id: "0x61ca29d3"
---

## Signature

```tl
messages.chatInviteJoinResultWebView#61ca29d3 bot_id:long query_id:long users:Vector<User> = messages.ChatInviteJoinResult;
```

## Result type

`messages.ChatInviteJoinResult`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| bot_id | long | — | — |  |
| query_id | long | — | — |  |
| users | Vector<User> | — | — |  |

## Python binding

```python
from miniproto.raw.types import MessagesChatInviteJoinResultWebView
```

Public access: `miniproto.raw.types.MessagesChatInviteJoinResultWebView`.

## Result family

[`messages.ChatInviteJoinResult`](/reference/telegram/types/results/messages-chat-invite-join-result/)

## Relationships

- Result family: [`messages.ChatInviteJoinResult`](/reference/telegram/types/results/messages-chat-invite-join-result/)
- Related constructors: [`messages.chatInviteJoinResultOk`](/reference/telegram/types/messages/chat-invite-join-result-ok/)
- Returned by: [`channels.joinChannel()`](/reference/telegram/functions/channels/join-channel/), [`messages.importChatInvite()`](/reference/telegram/functions/messages/import-chat-invite/)

[Schema sources](/reference/telegram/#provenance)
