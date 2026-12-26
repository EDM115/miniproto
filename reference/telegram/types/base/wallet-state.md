# walletState

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/wallet-state/

## Signature

```tl
walletState#95c5346b flags:# backup_enabled:flags.0?true can_export_phrase:flags.1?true can_enable_backup:flags.2?true address:string public_key:bytes balance:long = WalletState;
```

## Result type

`WalletState`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| backup_enabled | flags.0?true | flags.0 | — |  |
| can_export_phrase | flags.1?true | flags.1 | — |  |
| can_enable_backup | flags.2?true | flags.2 | — |  |
| address | string | — | — |  |
| public_key | bytes | — | — |  |
| balance | long | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| backup_enabled | 0 | Controlled by `flags`; present when this bit is set. |
| can_export_phrase | 1 | Controlled by `flags`; present when this bit is set. |
| can_enable_backup | 2 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import WalletState
```

Public access: `miniproto.raw.types.WalletState`.

## Result family

[`WalletState`](https://edm115.github.io/miniproto/reference/telegram/types/results/wallet-state.md)

## Relationships

- Result family: [`WalletState`](https://edm115.github.io/miniproto/reference/telegram/types/results/wallet-state.md)
- Related constructors: [`walletStateEmpty`](https://edm115.github.io/miniproto/reference/telegram/types/base/wallet-state-empty.md)
- Accepted by: [`updateWalletState`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-wallet-state.md)
- Returned by: [`wallet.disableBackup()`](https://edm115.github.io/miniproto/reference/telegram/functions/wallet/disable-backup.md), [`wallet.enableBackup()`](https://edm115.github.io/miniproto/reference/telegram/functions/wallet/enable-backup.md), [`wallet.getState()`](https://edm115.github.io/miniproto/reference/telegram/functions/wallet/get-state.md), [`wallet.replaceWallet()`](https://edm115.github.io/miniproto/reference/telegram/functions/wallet/replace-wallet.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
