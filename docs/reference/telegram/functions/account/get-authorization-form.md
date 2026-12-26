---
title: "account.getAuthorizationForm"
description: "Telegram function account.getAuthorizationForm() returning account.AuthorizationForm."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "account.getAuthorizationForm"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "account"
layer: 238
schema_source: "tdlib"
constructor_id: "0xa929597a"
---

## Signature

```tl
account.getAuthorizationForm#a929597a bot_id:long scope:string public_key:string = account.AuthorizationForm;
```

## Result type

`account.AuthorizationForm`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| bot_id | long | — | — |  |
| scope | string | — | — |  |
| public_key | string | — | — |  |

## Python binding

```python
from miniproto.raw.functions import AccountGetAuthorizationForm
```

Public access: `miniproto.raw.functions.AccountGetAuthorizationForm`.

## Result family

[`account.AuthorizationForm`](/reference/telegram/types/results/account-authorization-form/)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BOT_INVALID`](/reference/telegram/errors/bot-invalid/) | This is not a valid bot. |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](/reference/telegram/errors/business-connection-not-allowed/) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`PUBLIC_KEY_REQUIRED`](/reference/telegram/errors/public-key-required/) | A public key is required. |
| 401 | [`AUTH_KEY_UNREGISTERED`](/reference/telegram/errors/auth-key-unregistered/) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`account.AuthorizationForm`](/reference/telegram/types/results/account-authorization-form/)
Known selected constructors: [`account.authorizationForm`](/reference/telegram/types/account/authorization-form/)

## Availability evidence

- user only

[Schema sources](/reference/telegram/#provenance)
