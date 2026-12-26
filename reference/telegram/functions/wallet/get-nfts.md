# wallet.getNfts()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/wallet/get-nfts/

## Signature

```tl
wallet.getNfts#8c12f3a4 offset:string limit:int = wallet.NftItems;
```

## Result type

`wallet.NftItems`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| offset | string | — | — |  |
| limit | int | — | — |  |

## Python binding

```python
from miniproto.raw.functions import WalletGetNfts
```

Public access: `miniproto.raw.functions.WalletGetNfts`.

## Result family

[`wallet.NftItems`](https://edm115.github.io/miniproto/reference/telegram/types/results/wallet-nft-items.md)

## RPC errors

No RPC errors are mapped to this method by the pinned error database.

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`wallet.NftItems`](https://edm115.github.io/miniproto/reference/telegram/types/results/wallet-nft-items.md)
Known selected constructors: [`wallet.nftItems`](https://edm115.github.io/miniproto/reference/telegram/types/wallet/nft-items.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
