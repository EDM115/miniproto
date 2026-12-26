# messages.chatInviteJoinResultWebView

Source: https://edm115.github.io/miniproto/reference/telegram/types/messages/chat-invite-join-result-web-view/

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

[`messages.ChatInviteJoinResult`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-chat-invite-join-result.md)

## Relationships

- Result family: [`messages.ChatInviteJoinResult`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-chat-invite-join-result.md)
- Related constructors: [`messages.chatInviteJoinResultOk`](https://edm115.github.io/miniproto/reference/telegram/types/messages/chat-invite-join-result-ok.md)
- Returned by: [`channels.joinChannel()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/join-channel.md), [`messages.importChatInvite()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/import-chat-invite.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
