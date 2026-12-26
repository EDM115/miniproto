---
title: "account.saveSecureValue"
description: "Telegram function account.saveSecureValue() returning SecureValue."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "account.saveSecureValue"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "account"
layer: 238
schema_source: "tdlib"
constructor_id: "0x899fe31d"
---

## Signature

```tl
account.saveSecureValue#899fe31d value:InputSecureValue secure_secret_id:long = SecureValue;
```

## Result type

`SecureValue`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| value | InputSecureValue | — | — |  |
| secure_secret_id | long | — | — |  |

## Python binding

```python
from miniproto.raw.functions import AccountSaveSecureValue
```

Public access: `miniproto.raw.functions.AccountSaveSecureValue`.

## Result family

[`SecureValue`](/reference/telegram/types/results/secure-value/)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](/reference/telegram/errors/business-connection-not-allowed/) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`PASSWORD_REQUIRED`](/reference/telegram/errors/password-required/) | A [2FA password](https://core.telegram.org/api/srp) must be configured to use Telegram Passport. |
| 400 | [`SECURE_SECRET_REQUIRED`](/reference/telegram/errors/secure-secret-required/) | A secure secret is required. |
| 401 | [`AUTH_KEY_UNREGISTERED`](/reference/telegram/errors/auth-key-unregistered/) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

[`InputSecureValue`](/reference/telegram/types/results/input-secure-value/)
Known selected constructors: [`inputSecureValue`](/reference/telegram/types/base/input-secure-value/)

## Returned types

[`SecureValue`](/reference/telegram/types/results/secure-value/)
Known selected constructors: [`secureValue`](/reference/telegram/types/base/secure-value/)

## Related methods

[`account.getAllSecureValues()`](/reference/telegram/functions/account/get-all-secure-values/), [`account.getSecureValue()`](/reference/telegram/functions/account/get-secure-value/)

## Availability evidence

- user only

[Schema sources](/reference/telegram/#provenance)
