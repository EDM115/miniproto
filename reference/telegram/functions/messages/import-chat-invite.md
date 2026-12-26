# messages.importChatInvite()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/messages/import-chat-invite/

## Signature

```tl
messages.importChatInvite#de91436e hash:string = messages.ChatInviteJoinResult;
```

## Result type

`messages.ChatInviteJoinResult`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| hash | string | — | — |  |

## Python binding

```python
from miniproto.raw.functions import MessagesImportChatInvite
```

Public access: `miniproto.raw.functions.MessagesImportChatInvite`.

## Result family

[`messages.ChatInviteJoinResult`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-chat-invite-join-result.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`CHANNELS_TOO_MUCH`](https://edm115.github.io/miniproto/reference/telegram/errors/channels-too-much.md) | You have joined too many channels/supergroups. |
| 400 | [`CHANNEL_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/channel-invalid.md) | The provided channel is invalid. |
| 400 | [`CHANNEL_PRIVATE`](https://edm115.github.io/miniproto/reference/telegram/errors/channel-private.md) | You haven't joined this channel/supergroup. |
| 400 | [`CHAT_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/chat-invalid.md) | Invalid chat. |
| 400 | [`INVITE_HASH_EMPTY`](https://edm115.github.io/miniproto/reference/telegram/errors/invite-hash-empty.md) | The invite hash is empty. |
| 400 | [`INVITE_HASH_EXPIRED`](https://edm115.github.io/miniproto/reference/telegram/errors/invite-hash-expired.md) | The invite link has expired. |
| 400 | [`INVITE_HASH_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/invite-hash-invalid.md) | The invite hash is invalid. |
| 400 | [`INVITE_REQUEST_SENT`](https://edm115.github.io/miniproto/reference/telegram/errors/invite-request-sent.md) | You have successfully requested to join this chat or channel. |
| 400 | [`MSG_ID_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/msg-id-invalid.md) | Invalid message ID provided. |
| 400 | [`PEER_ID_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/peer-id-invalid.md) | The provided peer id is invalid. |
| 400 | [`STARS_PAYMENT_REQUIRED`](https://edm115.github.io/miniproto/reference/telegram/errors/stars-payment-required.md) | To import this chat invite link, you must first [pay for the associated Telegram Star subscription &raquo;](https://core.telegram.org/api/subscriptions#channel-subscriptions). |
| 400 | [`USERS_TOO_MUCH`](https://edm115.github.io/miniproto/reference/telegram/errors/users-too-much.md) | The maximum number of users has been exceeded (to create a chat, for example). |
| 400 | [`USER_ALREADY_PARTICIPANT`](https://edm115.github.io/miniproto/reference/telegram/errors/user-already-participant.md) | The user is already in the group. |
| 400 | [`USER_CHANNELS_TOO_MUCH`](https://edm115.github.io/miniproto/reference/telegram/errors/user-channels-too-much.md) | One of the users you tried to add is already in too many channels/supergroups. |
| 401 | [`AUTH_KEY_UNREGISTERED`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-key-unregistered.md) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |
| 406 | [`INVITE_HASH_EXPIRED`](https://edm115.github.io/miniproto/reference/telegram/errors/invite-hash-expired-406.md) | The invite link has expired. |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`messages.ChatInviteJoinResult`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-chat-invite-join-result.md)
Known selected constructors: [`messages.chatInviteJoinResultOk`](https://edm115.github.io/miniproto/reference/telegram/types/messages/chat-invite-join-result-ok.md), [`messages.chatInviteJoinResultWebView`](https://edm115.github.io/miniproto/reference/telegram/types/messages/chat-invite-join-result-web-view.md)

## Related methods

[`channels.joinChannel()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/join-channel.md)

## Availability evidence

- user only

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
