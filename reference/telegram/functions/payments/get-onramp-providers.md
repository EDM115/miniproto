# payments.getOnrampProviders()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/payments/get-onramp-providers/

## Signature

```tl
payments.getOnrampProviders#3f3e00dc flags:# crypto_currency:flags.0?string = Vector<OnrampProviderInfo>;
```

## Result type

`Vector<OnrampProviderInfo>`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| crypto_currency | flags.0?string | flags.0 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| crypto_currency | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.functions import PaymentsGetOnrampProviders
```

Public access: `miniproto.raw.functions.PaymentsGetOnrampProviders`.

## Result family

[`OnrampProviderInfo`](https://edm115.github.io/miniproto/reference/telegram/types/results/onramp-provider-info.md)

## RPC errors

No RPC errors are mapped to this method by the pinned error database.

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`OnrampProviderInfo`](https://edm115.github.io/miniproto/reference/telegram/types/results/onramp-provider-info.md)
Known selected constructors: [`onrampProviderInfo`](https://edm115.github.io/miniproto/reference/telegram/types/base/onramp-provider-info.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
