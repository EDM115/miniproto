---
title: "auth.exportLoginToken"
description: "Telegram function auth.exportLoginToken() returning auth.LoginToken."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "auth.exportLoginToken"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "auth"
layer: 238
schema_source: "tdlib"
constructor_id: "0xb7e085fe"
---

## Signature

```tl
auth.exportLoginToken#b7e085fe api_id:int api_hash:string except_ids:Vector<long> = auth.LoginToken;
```

## Result type

`auth.LoginToken`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| api_id | int | — | — |  |
| api_hash | string | — | — |  |
| except_ids | Vector<long> | — | — |  |

## Python binding

```python
from miniproto.raw.functions import AuthExportLoginToken
```

Public access: `miniproto.raw.functions.AuthExportLoginToken`.

## Result family

[`auth.LoginToken`](/reference/telegram/types/results/auth-login-token/)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`API_ID_INVALID`](/reference/telegram/errors/api-id-invalid/) | API ID invalid. |
| 400 | [`API_ID_PUBLISHED_FLOOD`](/reference/telegram/errors/api-id-published-flood/) | This API id was published somewhere, you can't use it now. |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](/reference/telegram/errors/business-connection-not-allowed/) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 500 | [`AUTH_RESTART`](/reference/telegram/errors/auth-restart/) | Restart the authorization process. |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`auth.LoginToken`](/reference/telegram/types/results/auth-login-token/)
Known selected constructors: [`auth.loginToken`](/reference/telegram/types/auth/login-token/), [`auth.loginTokenMigrateTo`](/reference/telegram/types/auth/login-token-migrate-to/), [`auth.loginTokenSuccess`](/reference/telegram/types/auth/login-token-success/)

## Related methods

[`auth.importLoginToken()`](/reference/telegram/functions/auth/import-login-token/)

## Availability evidence

- unauthenticated allowed
- user only

[Schema sources](/reference/telegram/#provenance)
