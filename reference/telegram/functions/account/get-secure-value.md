# account.getSecureValue()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/account/get-secure-value/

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

[`SecureValue`](https://edm115.github.io/miniproto/reference/telegram/types/results/secure-value.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 401 | [`AUTH_KEY_UNREGISTERED`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-key-unregistered.md) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

[`SecureValueType`](https://edm115.github.io/miniproto/reference/telegram/types/results/secure-value-type.md)
Known selected constructors: [`secureValueTypeAddress`](https://edm115.github.io/miniproto/reference/telegram/types/base/secure-value-type-address.md), [`secureValueTypeBankStatement`](https://edm115.github.io/miniproto/reference/telegram/types/base/secure-value-type-bank-statement.md), [`secureValueTypeDriverLicense`](https://edm115.github.io/miniproto/reference/telegram/types/base/secure-value-type-driver-license.md), [`secureValueTypeEmail`](https://edm115.github.io/miniproto/reference/telegram/types/base/secure-value-type-email.md), [`secureValueTypeIdentityCard`](https://edm115.github.io/miniproto/reference/telegram/types/base/secure-value-type-identity-card.md), [`secureValueTypeInternalPassport`](https://edm115.github.io/miniproto/reference/telegram/types/base/secure-value-type-internal-passport.md), [`secureValueTypePassport`](https://edm115.github.io/miniproto/reference/telegram/types/base/secure-value-type-passport.md), [`secureValueTypePassportRegistration`](https://edm115.github.io/miniproto/reference/telegram/types/base/secure-value-type-passport-registration.md), [`secureValueTypePersonalDetails`](https://edm115.github.io/miniproto/reference/telegram/types/base/secure-value-type-personal-details.md), [`secureValueTypePhone`](https://edm115.github.io/miniproto/reference/telegram/types/base/secure-value-type-phone.md), [`secureValueTypeRentalAgreement`](https://edm115.github.io/miniproto/reference/telegram/types/base/secure-value-type-rental-agreement.md), [`secureValueTypeTemporaryRegistration`](https://edm115.github.io/miniproto/reference/telegram/types/base/secure-value-type-temporary-registration.md), [`secureValueTypeUtilityBill`](https://edm115.github.io/miniproto/reference/telegram/types/base/secure-value-type-utility-bill.md)

## Returned types

[`SecureValue`](https://edm115.github.io/miniproto/reference/telegram/types/results/secure-value.md)
Known selected constructors: [`secureValue`](https://edm115.github.io/miniproto/reference/telegram/types/base/secure-value.md)

## Related methods

[`account.deleteSecureValue()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/delete-secure-value.md), [`account.getAllSecureValues()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/get-all-secure-values.md), [`account.saveSecureValue()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/save-secure-value.md)

## Availability evidence

- user only

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
