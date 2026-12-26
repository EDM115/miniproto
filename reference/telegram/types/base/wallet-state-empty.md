# walletStateEmpty

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/wallet-state-empty/

## Signature

```tl
walletStateEmpty#9cb9b2ec flags:# creating:flags.0?true = WalletState;
```

## Result type

`WalletState`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| creating | flags.0?true | flags.0 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| creating | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import WalletStateEmpty
```

Public access: `miniproto.raw.types.WalletStateEmpty`.

## Result family

[`WalletState`](https://edm115.github.io/miniproto/reference/telegram/types/results/wallet-state.md)

## Relationships

- Result family: [`WalletState`](https://edm115.github.io/miniproto/reference/telegram/types/results/wallet-state.md)
- Related constructors: [`walletState`](https://edm115.github.io/miniproto/reference/telegram/types/base/wallet-state.md)
- Accepted by: [`updateWalletState`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-wallet-state.md)
- Returned by: [`wallet.disableBackup()`](https://edm115.github.io/miniproto/reference/telegram/functions/wallet/disable-backup.md), [`wallet.enableBackup()`](https://edm115.github.io/miniproto/reference/telegram/functions/wallet/enable-backup.md), [`wallet.getState()`](https://edm115.github.io/miniproto/reference/telegram/functions/wallet/get-state.md), [`wallet.replaceWallet()`](https://edm115.github.io/miniproto/reference/telegram/functions/wallet/replace-wallet.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
