---
title: "chatlists.checkChatlistInvite"
description: "Telegram function chatlists.checkChatlistInvite() returning chatlists.ChatlistInvite."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "chatlists.checkChatlistInvite"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "chatlists"
layer: 238
schema_source: "tdlib"
constructor_id: "0x41c10fff"
---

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

[`chatlists.ChatlistInvite`](/reference/telegram/types/results/chatlists-chatlist-invite/)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](/reference/telegram/errors/business-connection-not-allowed/) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`INVITE_SLUG_EMPTY`](/reference/telegram/errors/invite-slug-empty/) | The specified invite slug is empty. |
| 400 | [`INVITE_SLUG_EXPIRED`](/reference/telegram/errors/invite-slug-expired/) | The specified chat folder link has expired. |
| 401 | [`AUTH_KEY_UNREGISTERED`](/reference/telegram/errors/auth-key-unregistered/) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`chatlists.ChatlistInvite`](/reference/telegram/types/results/chatlists-chatlist-invite/)
Known selected constructors: [`chatlists.chatlistInvite`](/reference/telegram/types/chatlists/chatlist-invite/), [`chatlists.chatlistInviteAlready`](/reference/telegram/types/chatlists/chatlist-invite-already/)

## Availability evidence

- user only

[Schema sources](/reference/telegram/#provenance)
