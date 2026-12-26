# userWallet

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/user-wallet/

## Signature

```tl
userWallet#454d2737 flags:# address:string balance:long public_key:flags.0?bytes state_init:flags.0?bytes = UserWallet;
```

## Result type

`UserWallet`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| address | string | — | — |  |
| balance | long | — | — |  |
| public_key | flags.0?bytes | flags.0 | — |  |
| state_init | flags.0?bytes | flags.0 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| public_key | 0 | Controlled by `flags`; present when this bit is set. |
| state_init | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import UserWallet
```

Public access: `miniproto.raw.types.UserWallet`.

## Result family

[`UserWallet`](https://edm115.github.io/miniproto/reference/telegram/types/results/user-wallet.md)

## Relationships

- Result family: [`UserWallet`](https://edm115.github.io/miniproto/reference/telegram/types/results/user-wallet.md)
- Accepted by: [`widgetQueryTypeSentTransaction`](https://edm115.github.io/miniproto/reference/telegram/types/base/widget-query-type-sent-transaction.md), [`widgetQueryTypeSignData`](https://edm115.github.io/miniproto/reference/telegram/types/base/widget-query-type-sign-data.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
