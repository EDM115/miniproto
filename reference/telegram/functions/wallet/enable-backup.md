# wallet.enableBackup()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/wallet/enable-backup/

## Signature

```tl
wallet.enableBackup#4500c525 flags:# parts:Vector<bytes> new_public_key:flags.1?bytes proof:flags.2?WalletOwnershipProof = WalletState;
```

## Result type

`WalletState`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| parts | Vector<bytes> | — | — |  |
| new_public_key | flags.1?bytes | flags.1 | — |  |
| proof | flags.2?WalletOwnershipProof | flags.2 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| new_public_key | 1 | Controlled by `flags`; present when this bit is set. |
| proof | 2 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.functions import WalletEnableBackup
```

Public access: `miniproto.raw.functions.WalletEnableBackup`.

## Result family

[`WalletState`](https://edm115.github.io/miniproto/reference/telegram/types/results/wallet-state.md)

## RPC errors

No RPC errors are mapped to this method by the pinned error database.

## Accepted types

[`WalletOwnershipProof`](https://edm115.github.io/miniproto/reference/telegram/types/results/wallet-ownership-proof.md)
Known selected constructors: [`walletOwnershipProof`](https://edm115.github.io/miniproto/reference/telegram/types/base/wallet-ownership-proof.md)

## Returned types

[`WalletState`](https://edm115.github.io/miniproto/reference/telegram/types/results/wallet-state.md)
Known selected constructors: [`walletState`](https://edm115.github.io/miniproto/reference/telegram/types/base/wallet-state.md), [`walletStateEmpty`](https://edm115.github.io/miniproto/reference/telegram/types/base/wallet-state-empty.md)

## Related methods

[`wallet.disableBackup()`](https://edm115.github.io/miniproto/reference/telegram/functions/wallet/disable-backup.md), [`wallet.getState()`](https://edm115.github.io/miniproto/reference/telegram/functions/wallet/get-state.md), [`wallet.replaceWallet()`](https://edm115.github.io/miniproto/reference/telegram/functions/wallet/replace-wallet.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
