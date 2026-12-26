# chatlists.checkChatlistInvite()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/chatlists/check-chatlist-invite/

## Signature

```tl
chatlists.checkChatlistInvite#41c10fff slug:string = chatlists.ChatlistInvite;
```

## Result type

`chatlists.ChatlistInvite`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| slug | string | — | — |  |

## Python binding

```python
from miniproto.raw.functions import ChatlistsCheckChatlistInvite
```

Public access: `miniproto.raw.functions.ChatlistsCheckChatlistInvite`.

## Result family

[`chatlists.ChatlistInvite`](https://edm115.github.io/miniproto/reference/telegram/types/results/chatlists-chatlist-invite.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`INVITE_SLUG_EMPTY`](https://edm115.github.io/miniproto/reference/telegram/errors/invite-slug-empty.md) | The specified invite slug is empty. |
| 400 | [`INVITE_SLUG_EXPIRED`](https://edm115.github.io/miniproto/reference/telegram/errors/invite-slug-expired.md) | The specified chat folder link has expired. |
| 401 | [`AUTH_KEY_UNREGISTERED`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-key-unregistered.md) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`chatlists.ChatlistInvite`](https://edm115.github.io/miniproto/reference/telegram/types/results/chatlists-chatlist-invite.md)
Known selected constructors: [`chatlists.chatlistInvite`](https://edm115.github.io/miniproto/reference/telegram/types/chatlists/chatlist-invite.md), [`chatlists.chatlistInviteAlready`](https://edm115.github.io/miniproto/reference/telegram/types/chatlists/chatlist-invite-already.md)

## Availability evidence

- user only

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
