---
title: "account.getSecureValue"
description: "Telegram function account.getSecureValue() returning Vector<SecureValue>."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "account.getSecureValue"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "account"
layer: 238
schema_source: "tdlib"
constructor_id: "0x73665bc2"
---

## Signature

```tl
account.getSecureValue#73665bc2 types:Vector<SecureValueType> = Vector<SecureValue>;
```

## Result type

`Vector<SecureValue>`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| types | Vector<SecureValueType> | — | — |  |

## Python binding

```python
from miniproto.raw.functions import AccountGetSecureValue
```

Public access: `miniproto.raw.functions.AccountGetSecureValue`.

## Result family

[`SecureValue`](/reference/telegram/types/results/secure-value/)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](/reference/telegram/errors/business-connection-not-allowed/) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 401 | [`AUTH_KEY_UNREGISTERED`](/reference/telegram/errors/auth-key-unregistered/) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

[`SecureValueType`](/reference/telegram/types/results/secure-value-type/)
Known selected constructors: [`secureValueTypeAddress`](/reference/telegram/types/base/secure-value-type-address/), [`secureValueTypeBankStatement`](/reference/telegram/types/base/secure-value-type-bank-statement/), [`secureValueTypeDriverLicense`](/reference/telegram/types/base/secure-value-type-driver-license/), [`secureValueTypeEmail`](/reference/telegram/types/base/secure-value-type-email/), [`secureValueTypeIdentityCard`](/reference/telegram/types/base/secure-value-type-identity-card/), [`secureValueTypeInternalPassport`](/reference/telegram/types/base/secure-value-type-internal-passport/), [`secureValueTypePassport`](/reference/telegram/types/base/secure-value-type-passport/), [`secureValueTypePassportRegistration`](/reference/telegram/types/base/secure-value-type-passport-registration/), [`secureValueTypePersonalDetails`](/reference/telegram/types/base/secure-value-type-personal-details/), [`secureValueTypePhone`](/reference/telegram/types/base/secure-value-type-phone/), [`secureValueTypeRentalAgreement`](/reference/telegram/types/base/secure-value-type-rental-agreement/), [`secureValueTypeTemporaryRegistration`](/reference/telegram/types/base/secure-value-type-temporary-registration/), [`secureValueTypeUtilityBill`](/reference/telegram/types/base/secure-value-type-utility-bill/)

## Returned types

[`SecureValue`](/reference/telegram/types/results/secure-value/)
Known selected constructors: [`secureValue`](/reference/telegram/types/base/secure-value/)

## Related methods

[`account.deleteSecureValue()`](/reference/telegram/functions/account/delete-secure-value/), [`account.getAllSecureValues()`](/reference/telegram/functions/account/get-all-secure-values/), [`account.saveSecureValue()`](/reference/telegram/functions/account/save-secure-value/)

## Availability evidence

- user only

[Schema sources](/reference/telegram/#provenance)
