---
title: "account.editBusinessChatLink"
description: "Telegram function account.editBusinessChatLink() returning BusinessChatLink."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "account.editBusinessChatLink"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "account"
layer: 238
schema_source: "tdlib"
constructor_id: "0x8c3410af"
---

## Signature

```tl
account.editBusinessChatLink#8c3410af slug:string link:InputBusinessChatLink = BusinessChatLink;
```

## Result type

`BusinessChatLink`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| slug | string | — | — |  |
| link | InputBusinessChatLink | — | — |  |

## Python binding

```python
from miniproto.raw.functions import AccountEditBusinessChatLink
```

Public access: `miniproto.raw.functions.AccountEditBusinessChatLink`.

## Result family

[`BusinessChatLink`](/reference/telegram/types/results/business-chat-link/)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](/reference/telegram/errors/business-connection-not-allowed/) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`CHATLINK_SLUG_EMPTY`](/reference/telegram/errors/chatlink-slug-empty/) | The specified slug is empty. |
| 401 | [`AUTH_KEY_UNREGISTERED`](/reference/telegram/errors/auth-key-unregistered/) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |
| 403 | [`PREMIUM_ACCOUNT_REQUIRED`](/reference/telegram/errors/premium-account-required-403/) | A premium account is required to execute this action. |

## Accepted types

[`InputBusinessChatLink`](/reference/telegram/types/results/input-business-chat-link/)
Known selected constructors: [`inputBusinessChatLink`](/reference/telegram/types/base/input-business-chat-link/)

## Returned types

[`BusinessChatLink`](/reference/telegram/types/results/business-chat-link/)
Known selected constructors: [`businessChatLink`](/reference/telegram/types/base/business-chat-link/)

## Related methods

[`account.createBusinessChatLink()`](/reference/telegram/functions/account/create-business-chat-link/)

## Availability evidence

- user only

[Schema sources](/reference/telegram/#provenance)
