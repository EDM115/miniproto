# secureValue

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/secure-value/

## Signature

```tl
secureValue#187fa0ca flags:# type:SecureValueType data:flags.0?SecureData front_side:flags.1?SecureFile reverse_side:flags.2?SecureFile selfie:flags.3?SecureFile translation:flags.6?Vector<SecureFile> files:flags.4?Vector<SecureFile> plain_data:flags.5?SecurePlainData hash:bytes = SecureValue;
```

## Result type

`SecureValue`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| type | SecureValueType | — | — |  |
| data | flags.0?SecureData | flags.0 | — |  |
| front_side | flags.1?SecureFile | flags.1 | — |  |
| reverse_side | flags.2?SecureFile | flags.2 | — |  |
| selfie | flags.3?SecureFile | flags.3 | — |  |
| translation | flags.6?Vector<SecureFile> | flags.6 | — |  |
| files | flags.4?Vector<SecureFile> | flags.4 | — |  |
| plain_data | flags.5?SecurePlainData | flags.5 | — |  |
| hash | bytes | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| data | 0 | Controlled by `flags`; present when this bit is set. |
| front_side | 1 | Controlled by `flags`; present when this bit is set. |
| reverse_side | 2 | Controlled by `flags`; present when this bit is set. |
| selfie | 3 | Controlled by `flags`; present when this bit is set. |
| translation | 6 | Controlled by `flags`; present when this bit is set. |
| files | 4 | Controlled by `flags`; present when this bit is set. |
| plain_data | 5 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import SecureValue
```

Public access: `miniproto.raw.types.SecureValue`.

## Result family

[`SecureValue`](https://edm115.github.io/miniproto/reference/telegram/types/results/secure-value.md)

## Relationships

- Result family: [`SecureValue`](https://edm115.github.io/miniproto/reference/telegram/types/results/secure-value.md)
- Accepted by: [`account.authorizationForm`](https://edm115.github.io/miniproto/reference/telegram/types/account/authorization-form.md), [`messageActionSecureValuesSentMe`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-secure-values-sent-me.md)
- Returned by: [`account.getAllSecureValues()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/get-all-secure-values.md), [`account.getSecureValue()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/get-secure-value.md), [`account.saveSecureValue()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/save-secure-value.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
