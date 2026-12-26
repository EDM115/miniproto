# onrampProviderInfo

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/onramp-provider-info/

## Signature

```tl
onrampProviderInfo#0dc27582 flags:# supports_base_currencies:flags.0?true supports_limits:flags.1?true supports_quote:flags.2?true id:string name:string crypto_currencies:Vector<string> = OnrampProviderInfo;
```

## Result type

`OnrampProviderInfo`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| supports_base_currencies | flags.0?true | flags.0 | — |  |
| supports_limits | flags.1?true | flags.1 | — |  |
| supports_quote | flags.2?true | flags.2 | — |  |
| id | string | — | — |  |
| name | string | — | — |  |
| crypto_currencies | Vector<string> | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| supports_base_currencies | 0 | Controlled by `flags`; present when this bit is set. |
| supports_limits | 1 | Controlled by `flags`; present when this bit is set. |
| supports_quote | 2 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import OnrampProviderInfo
```

Public access: `miniproto.raw.types.OnrampProviderInfo`.

## Result family

[`OnrampProviderInfo`](https://edm115.github.io/miniproto/reference/telegram/types/results/onramp-provider-info.md)

## Relationships

- Result family: [`OnrampProviderInfo`](https://edm115.github.io/miniproto/reference/telegram/types/results/onramp-provider-info.md)
- Returned by: [`payments.getOnrampProviders()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/get-onramp-providers.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
