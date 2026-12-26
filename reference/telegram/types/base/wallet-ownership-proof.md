# walletOwnershipProof

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/wallet-ownership-proof/

## Signature

```tl
walletOwnershipProof#60bccb0d timestamp:int signature:bytes = WalletOwnershipProof;
```

## Result type

`WalletOwnershipProof`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| timestamp | int | — | — |  |
| signature | bytes | — | — |  |

## Python binding

```python
from miniproto.raw.types import WalletOwnershipProof
```

Public access: `miniproto.raw.types.WalletOwnershipProof`.

## Result family

[`WalletOwnershipProof`](https://edm115.github.io/miniproto/reference/telegram/types/results/wallet-ownership-proof.md)

## Relationships

- Result family: [`WalletOwnershipProof`](https://edm115.github.io/miniproto/reference/telegram/types/results/wallet-ownership-proof.md)
- Accepted by: [`wallet.disableBackup()`](https://edm115.github.io/miniproto/reference/telegram/functions/wallet/disable-backup.md), [`wallet.enableBackup()`](https://edm115.github.io/miniproto/reference/telegram/functions/wallet/enable-backup.md), [`inputTonConnectOauthSession`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-ton-connect-oauth-session.md), [`inputWalletImported`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-wallet-imported.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
