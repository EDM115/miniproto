---
title: "messages.chatInviteJoinResultOk"
description: "Telegram type messages.chatInviteJoinResultOk returning messages.ChatInviteJoinResult."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "messages.chatInviteJoinResultOk"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
layer: 238
schema_source: "tdlib"
constructor_id: "0x445663a7"
---

## Signature

```tl
messages.chatInviteJoinResultOk#445663a7 updates:Updates = messages.ChatInviteJoinResult;
```

## Result type

`messages.ChatInviteJoinResult`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| updates | Updates | — | — |  |

## Python binding

```python
from miniproto.raw.types import MessagesChatInviteJoinResultOk
```

Public access: `miniproto.raw.types.MessagesChatInviteJoinResultOk`.

## Result family

[`messages.ChatInviteJoinResult`](/reference/telegram/types/results/messages-chat-invite-join-result/)

## Relationships

- Result family: [`messages.ChatInviteJoinResult`](/reference/telegram/types/results/messages-chat-invite-join-result/)
- Related constructors: [`messages.chatInviteJoinResultWebView`](/reference/telegram/types/messages/chat-invite-join-result-web-view/)
- Returned by: [`channels.joinChannel()`](/reference/telegram/functions/channels/join-channel/), [`messages.importChatInvite()`](/reference/telegram/functions/messages/import-chat-invite/)

[Schema sources](/reference/telegram/#provenance)
