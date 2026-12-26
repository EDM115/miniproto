# wallet.getState()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/wallet/get-state/

## Signature

```tl
wallet.getState#ab83b33a = WalletState;
```

## Result type

`WalletState`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| — | — | — | — | This declaration has no parameters. |

## Python binding

```python
from miniproto.raw.functions import WalletGetState
```

Public access: `miniproto.raw.functions.WalletGetState`.

## Result family

[`WalletState`](https://edm115.github.io/miniproto/reference/telegram/types/results/wallet-state.md)

## RPC errors

No RPC errors are mapped to this method by the pinned error database.

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`WalletState`](https://edm115.github.io/miniproto/reference/telegram/types/results/wallet-state.md)
Known selected constructors: [`walletState`](https://edm115.github.io/miniproto/reference/telegram/types/base/wallet-state.md), [`walletStateEmpty`](https://edm115.github.io/miniproto/reference/telegram/types/base/wallet-state-empty.md)

## Related methods

[`wallet.disableBackup()`](https://edm115.github.io/miniproto/reference/telegram/functions/wallet/disable-backup.md), [`wallet.enableBackup()`](https://edm115.github.io/miniproto/reference/telegram/functions/wallet/enable-backup.md), [`wallet.replaceWallet()`](https://edm115.github.io/miniproto/reference/telegram/functions/wallet/replace-wallet.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
