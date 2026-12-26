# walletUserAddress

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/wallet-user-address/

## Signature

```tl
walletUserAddress#fe78eecc flags:# user_id:flags.0?long address:string public_key:bytes = WalletUserAddress;
```

## Result type

`WalletUserAddress`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| user_id | flags.0?long | flags.0 | — |  |
| address | string | — | — |  |
| public_key | bytes | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| user_id | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import WalletUserAddress
```

Public access: `miniproto.raw.types.WalletUserAddress`.

## Result family

[`WalletUserAddress`](https://edm115.github.io/miniproto/reference/telegram/types/results/wallet-user-address.md)

## Relationships

- Result family: [`WalletUserAddress`](https://edm115.github.io/miniproto/reference/telegram/types/results/wallet-user-address.md)
- Accepted by: [`wallet.userAddresses`](https://edm115.github.io/miniproto/reference/telegram/types/wallet/user-addresses.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
