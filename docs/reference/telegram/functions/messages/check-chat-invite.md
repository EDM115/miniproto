---
title: "messages.checkChatInvite"
description: "Telegram function messages.checkChatInvite() returning ChatInvite."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "messages.checkChatInvite"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "messages"
layer: 238
schema_source: "tdlib"
constructor_id: "0x3eadb1bb"
---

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

[`ChatInvite`](/reference/telegram/types/results/chat-invite/)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](/reference/telegram/errors/business-connection-not-allowed/) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`INVITE_HASH_EMPTY`](/reference/telegram/errors/invite-hash-empty/) | The invite hash is empty. |
| 400 | [`INVITE_HASH_EXPIRED`](/reference/telegram/errors/invite-hash-expired/) | The invite link has expired. |
| 400 | [`INVITE_HASH_INVALID`](/reference/telegram/errors/invite-hash-invalid/) | The invite hash is invalid. |
| 401 | [`AUTH_KEY_UNREGISTERED`](/reference/telegram/errors/auth-key-unregistered/) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |
| 406 | [`CHANNEL_PRIVATE`](/reference/telegram/errors/channel-private-406/) | You haven't joined this channel/supergroup. |
| 406 | [`INVITE_HASH_EXPIRED`](/reference/telegram/errors/invite-hash-expired-406/) | The invite link has expired. |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`ChatInvite`](/reference/telegram/types/results/chat-invite/)
Known selected constructors: [`chatInvite`](/reference/telegram/types/base/chat-invite/), [`chatInviteAlready`](/reference/telegram/types/base/chat-invite-already/), [`chatInvitePeek`](/reference/telegram/types/base/chat-invite-peek/)

## Availability evidence

- user only

[Schema sources](/reference/telegram/#provenance)
