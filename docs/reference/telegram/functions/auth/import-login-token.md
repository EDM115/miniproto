---
title: "auth.importLoginToken"
description: "Telegram function auth.importLoginToken() returning auth.LoginToken."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "auth.importLoginToken"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "auth"
layer: 238
schema_source: "tdlib"
constructor_id: "0x95ac5ce4"
---

## Signature

```tl
auth.importLoginToken#95ac5ce4 token:bytes = auth.LoginToken;
```

## Result type

`auth.LoginToken`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| token | bytes | — | — |  |

## Python binding

```python
from miniproto.raw.functions import AuthImportLoginToken
```

Public access: `miniproto.raw.functions.AuthImportLoginToken`.

## Result family

[`auth.LoginToken`](/reference/telegram/types/results/auth-login-token/)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`AUTH_TOKEN_ALREADY_ACCEPTED`](/reference/telegram/errors/auth-token-already-accepted/) | The specified auth token was already accepted. |
| 400 | [`AUTH_TOKEN_EXPIRED`](/reference/telegram/errors/auth-token-expired/) | The authorization token has expired. |
| 400 | [`AUTH_TOKEN_INVALID`](/reference/telegram/errors/auth-token-invalid/) | The specified auth token is invalid. |
| 400 | [`AUTH_TOKEN_INVALIDX`](/reference/telegram/errors/auth-token-invalidx/) | The specified auth token is invalid. |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](/reference/telegram/errors/business-connection-not-allowed/) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`auth.LoginToken`](/reference/telegram/types/results/auth-login-token/)
Known selected constructors: [`auth.loginToken`](/reference/telegram/types/auth/login-token/), [`auth.loginTokenMigrateTo`](/reference/telegram/types/auth/login-token-migrate-to/), [`auth.loginTokenSuccess`](/reference/telegram/types/auth/login-token-success/)

## Related methods

[`auth.exportLoginToken()`](/reference/telegram/functions/auth/export-login-token/)

## Availability evidence

- unauthenticated allowed
- user only

[Schema sources](/reference/telegram/#provenance)
