# wallet.holderDc

Source: https://edm115.github.io/miniproto/reference/telegram/types/wallet/holder-dc/

## Signature

```tl
wallet.holderDc#f9d612ef dc:int public_key:bytes = wallet.HolderDc;
```

## Result type

`wallet.HolderDc`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| dc | int | — | — |  |
| public_key | bytes | — | — |  |

## Python binding

```python
from miniproto.raw.types import WalletHolderDc
```

Public access: `miniproto.raw.types.WalletHolderDc`.

## Result family

[`wallet.HolderDc`](https://edm115.github.io/miniproto/reference/telegram/types/results/wallet-holder-dc.md)

## Relationships

- Result family: [`wallet.HolderDc`](https://edm115.github.io/miniproto/reference/telegram/types/results/wallet-holder-dc.md)
- Returned by: [`wallet.getBackupHolderDcs()`](https://edm115.github.io/miniproto/reference/telegram/functions/wallet/get-backup-holder-dcs.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
