# wallet.userAddresses

Source: https://edm115.github.io/miniproto/reference/telegram/types/wallet/user-addresses/

## Signature

```tl
wallet.userAddresses#928e7b55 addresses:Vector<WalletUserAddress> users:Vector<User> = wallet.UserAddresses;
```

## Result type

`wallet.UserAddresses`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| addresses | Vector<WalletUserAddress> | — | — |  |
| users | Vector<User> | — | — |  |

## Python binding

```python
from miniproto.raw.types import WalletUserAddresses
```

Public access: `miniproto.raw.types.WalletUserAddresses`.

## Result family

[`wallet.UserAddresses`](https://edm115.github.io/miniproto/reference/telegram/types/results/wallet-user-addresses.md)

## Relationships

- Result family: [`wallet.UserAddresses`](https://edm115.github.io/miniproto/reference/telegram/types/results/wallet-user-addresses.md)
- Returned by: [`wallet.getUserAddresses()`](https://edm115.github.io/miniproto/reference/telegram/functions/wallet/get-user-addresses.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
