# messages.checkChatInvite()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/messages/check-chat-invite/

## Signature

```tl
messages.checkChatInvite#3eadb1bb hash:string = ChatInvite;
```

## Result type

`ChatInvite`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| hash | string | — | — |  |

## Python binding

```python
from miniproto.raw.functions import MessagesCheckChatInvite
```

Public access: `miniproto.raw.functions.MessagesCheckChatInvite`.

## Result family

[`ChatInvite`](https://edm115.github.io/miniproto/reference/telegram/types/results/chat-invite.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`INVITE_HASH_EMPTY`](https://edm115.github.io/miniproto/reference/telegram/errors/invite-hash-empty.md) | The invite hash is empty. |
| 400 | [`INVITE_HASH_EXPIRED`](https://edm115.github.io/miniproto/reference/telegram/errors/invite-hash-expired.md) | The invite link has expired. |
| 400 | [`INVITE_HASH_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/invite-hash-invalid.md) | The invite hash is invalid. |
| 401 | [`AUTH_KEY_UNREGISTERED`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-key-unregistered.md) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |
| 406 | [`CHANNEL_PRIVATE`](https://edm115.github.io/miniproto/reference/telegram/errors/channel-private-406.md) | You haven't joined this channel/supergroup. |
| 406 | [`INVITE_HASH_EXPIRED`](https://edm115.github.io/miniproto/reference/telegram/errors/invite-hash-expired-406.md) | The invite link has expired. |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`ChatInvite`](https://edm115.github.io/miniproto/reference/telegram/types/results/chat-invite.md)
Known selected constructors: [`chatInvite`](https://edm115.github.io/miniproto/reference/telegram/types/base/chat-invite.md), [`chatInviteAlready`](https://edm115.github.io/miniproto/reference/telegram/types/base/chat-invite-already.md), [`chatInvitePeek`](https://edm115.github.io/miniproto/reference/telegram/types/base/chat-invite-peek.md)

## Availability evidence

- user only

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
