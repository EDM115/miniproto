# account.authorizationForm

Source: https://edm115.github.io/miniproto/reference/telegram/types/account/authorization-form/

## Signature

```tl
account.authorizationForm#ad2e1cd8 flags:# required_types:Vector<SecureRequiredType> values:Vector<SecureValue> errors:Vector<SecureValueError> users:Vector<User> privacy_policy_url:flags.0?string = account.AuthorizationForm;
```

## Result type

`account.AuthorizationForm`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| required_types | Vector<SecureRequiredType> | — | — |  |
| values | Vector<SecureValue> | — | — |  |
| errors | Vector<SecureValueError> | — | — |  |
| users | Vector<User> | — | — |  |
| privacy_policy_url | flags.0?string | flags.0 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| privacy_policy_url | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import AccountAuthorizationForm
```

Public access: `miniproto.raw.types.AccountAuthorizationForm`.

## Result family

[`account.AuthorizationForm`](https://edm115.github.io/miniproto/reference/telegram/types/results/account-authorization-form.md)

## Relationships

- Result family: [`account.AuthorizationForm`](https://edm115.github.io/miniproto/reference/telegram/types/results/account-authorization-form.md)
- Returned by: [`account.getAuthorizationForm()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/get-authorization-form.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
