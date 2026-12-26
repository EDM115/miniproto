---
title: "auth.initPasskeyLogin"
description: "Telegram function auth.initPasskeyLogin() returning auth.PasskeyLoginOptions."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "auth.initPasskeyLogin"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "auth"
layer: 238
schema_source: "tdlib"
constructor_id: "0x518ad0b7"
---

## Signature

```tl
auth.initPasskeyLogin#518ad0b7 api_id:int api_hash:string = auth.PasskeyLoginOptions;
```

## Result type

`auth.PasskeyLoginOptions`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| api_id | int | — | — |  |
| api_hash | string | — | — |  |

## Python binding

```python
from miniproto.raw.functions import AuthInitPasskeyLogin
```

Public access: `miniproto.raw.functions.AuthInitPasskeyLogin`.

## Result family

[`auth.PasskeyLoginOptions`](/reference/telegram/types/results/auth-passkey-login-options/)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`API_ID_INVALID`](/reference/telegram/errors/api-id-invalid/) | API ID invalid. |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](/reference/telegram/errors/business-connection-not-allowed/) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 500 | [`AUTH_RESTART`](/reference/telegram/errors/auth-restart/) | Restart the authorization process. |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`auth.PasskeyLoginOptions`](/reference/telegram/types/results/auth-passkey-login-options/)
Known selected constructors: [`auth.passkeyLoginOptions`](/reference/telegram/types/auth/passkey-login-options/)

## Availability evidence

- unauthenticated allowed
- user only

[Schema sources](/reference/telegram/#provenance)
