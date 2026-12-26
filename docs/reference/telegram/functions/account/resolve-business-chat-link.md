---
title: "account.resolveBusinessChatLink"
description: "Telegram function account.resolveBusinessChatLink() returning account.ResolvedBusinessChatLinks."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "account.resolveBusinessChatLink"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "account"
layer: 238
schema_source: "tdlib"
constructor_id: "0x5492e5ee"
---

## Signature

```tl
account.resolveBusinessChatLink#5492e5ee slug:string = account.ResolvedBusinessChatLinks;
```

## Result type

`account.ResolvedBusinessChatLinks`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| slug | string | — | — |  |

## Python binding

```python
from miniproto.raw.functions import AccountResolveBusinessChatLink
```

Public access: `miniproto.raw.functions.AccountResolveBusinessChatLink`.

## Result family

[`account.ResolvedBusinessChatLinks`](/reference/telegram/types/results/account-resolved-business-chat-links/)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](/reference/telegram/errors/business-connection-not-allowed/) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`CHATLINK_SLUG_EMPTY`](/reference/telegram/errors/chatlink-slug-empty/) | The specified slug is empty. |
| 400 | [`CHATLINK_SLUG_EXPIRED`](/reference/telegram/errors/chatlink-slug-expired/) | The specified [business chat link](https://core.telegram.org/api/business#business-chat-links) has expired. |
| 401 | [`AUTH_KEY_UNREGISTERED`](/reference/telegram/errors/auth-key-unregistered/) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`account.ResolvedBusinessChatLinks`](/reference/telegram/types/results/account-resolved-business-chat-links/)
Known selected constructors: [`account.resolvedBusinessChatLinks`](/reference/telegram/types/account/resolved-business-chat-links/)

## Availability evidence

- user only

[Schema sources](/reference/telegram/#provenance)
