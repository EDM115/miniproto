# secureRequiredType

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/secure-required-type/

## Signature

```tl
secureRequiredType#829d99da flags:# native_names:flags.0?true selfie_required:flags.1?true translation_required:flags.2?true type:SecureValueType = SecureRequiredType;
```

## Result type

`SecureRequiredType`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| native_names | flags.0?true | flags.0 | — |  |
| selfie_required | flags.1?true | flags.1 | — |  |
| translation_required | flags.2?true | flags.2 | — |  |
| type | SecureValueType | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| native_names | 0 | Controlled by `flags`; present when this bit is set. |
| selfie_required | 1 | Controlled by `flags`; present when this bit is set. |
| translation_required | 2 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import SecureRequiredType
```

Public access: `miniproto.raw.types.SecureRequiredType`.

## Result family

[`SecureRequiredType`](https://edm115.github.io/miniproto/reference/telegram/types/results/secure-required-type.md)

## Relationships

- Result family: [`SecureRequiredType`](https://edm115.github.io/miniproto/reference/telegram/types/results/secure-required-type.md)
- Related constructors: [`secureRequiredTypeOneOf`](https://edm115.github.io/miniproto/reference/telegram/types/base/secure-required-type-one-of.md)
- Accepted by: [`account.authorizationForm`](https://edm115.github.io/miniproto/reference/telegram/types/account/authorization-form.md), [`secureRequiredTypeOneOf`](https://edm115.github.io/miniproto/reference/telegram/types/base/secure-required-type-one-of.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
