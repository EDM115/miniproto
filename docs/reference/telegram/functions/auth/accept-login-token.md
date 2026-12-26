---
title: "auth.acceptLoginToken"
description: "Telegram function auth.acceptLoginToken() returning Authorization."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "auth.acceptLoginToken"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "auth"
layer: 238
schema_source: "tdlib"
constructor_id: "0xe894ad4d"
---

## Signature

```tl
auth.acceptLoginToken#e894ad4d token:bytes = Authorization;
```

## Result type

`Authorization`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| token | bytes | — | — |  |

## Python binding

```python
from miniproto.raw.functions import AuthAcceptLoginToken
```

Public access: `miniproto.raw.functions.AuthAcceptLoginToken`.

## Result family

[`Authorization`](/reference/telegram/types/results/authorization/)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`AUTH_TOKEN_ALREADY_ACCEPTED`](/reference/telegram/errors/auth-token-already-accepted/) | The specified auth token was already accepted. |
| 400 | [`AUTH_TOKEN_EXCEPTION`](/reference/telegram/errors/auth-token-exception/) | An error occurred while importing the auth token. |
| 400 | [`AUTH_TOKEN_EXPIRED`](/reference/telegram/errors/auth-token-expired/) | The authorization token has expired. |
| 400 | [`AUTH_TOKEN_INVALIDX`](/reference/telegram/errors/auth-token-invalidx/) | The specified auth token is invalid. |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](/reference/telegram/errors/business-connection-not-allowed/) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 401 | [`AUTH_KEY_UNREGISTERED`](/reference/telegram/errors/auth-key-unregistered/) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`Authorization`](/reference/telegram/types/results/authorization/)
Known selected constructors: [`authorization`](/reference/telegram/types/base/authorization/)

## Availability evidence

- user only

[Schema sources](/reference/telegram/#provenance)
