# messages.chatInviteJoinResultOk

Source: https://edm115.github.io/miniproto/reference/telegram/types/messages/chat-invite-join-result-ok/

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

[`messages.ChatInviteJoinResult`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-chat-invite-join-result.md)

## Relationships

- Result family: [`messages.ChatInviteJoinResult`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-chat-invite-join-result.md)
- Related constructors: [`messages.chatInviteJoinResultWebView`](https://edm115.github.io/miniproto/reference/telegram/types/messages/chat-invite-join-result-web-view.md)
- Returned by: [`channels.joinChannel()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/join-channel.md), [`messages.importChatInvite()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/import-chat-invite.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
