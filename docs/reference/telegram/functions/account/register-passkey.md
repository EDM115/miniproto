---
title: "account.registerPasskey"
description: "Telegram function account.registerPasskey() returning Passkey."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "account.registerPasskey"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "account"
layer: 238
schema_source: "tdlib"
constructor_id: "0x55b41fd6"
---

## Signature

```tl
account.registerPasskey#55b41fd6 credential:InputPasskeyCredential = Passkey;
```

## Result type

`Passkey`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| credential | InputPasskeyCredential | — | — |  |

## Python binding

```python
from miniproto.raw.functions import AccountRegisterPasskey
```

Public access: `miniproto.raw.functions.AccountRegisterPasskey`.

## Result family

[`Passkey`](/reference/telegram/types/results/passkey/)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](/reference/telegram/errors/business-connection-not-allowed/) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`CREDENTIAL_INVALID`](/reference/telegram/errors/credential-invalid/) | The specified credential is invalid. |
| 400 | [`PASSKEY_ORIGIN_MISMATCH`](/reference/telegram/errors/passkey-origin-mismatch/) | Third-party clients currently don't support passkeys even when changing the origin. |
| 401 | [`AUTH_KEY_UNREGISTERED`](/reference/telegram/errors/auth-key-unregistered/) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

[`InputPasskeyCredential`](/reference/telegram/types/results/input-passkey-credential/)
Known selected constructors: [`inputPasskeyCredentialPublicKey`](/reference/telegram/types/base/input-passkey-credential-public-key/)

## Returned types

[`Passkey`](/reference/telegram/types/results/passkey/)
Known selected constructors: [`passkey`](/reference/telegram/types/base/passkey/)

## Related methods

[`auth.finishPasskeyLogin()`](/reference/telegram/functions/auth/finish-passkey-login/)

## Availability evidence

- user only

[Schema sources](/reference/telegram/#provenance)
