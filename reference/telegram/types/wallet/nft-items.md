# wallet.nftItems

Source: https://edm115.github.io/miniproto/reference/telegram/types/wallet/nft-items/

## Signature

```tl
wallet.nftItems#794d486f flags:# items:Vector<wallet.NftItem> next_offset:flags.0?string = wallet.NftItems;
```

## Result type

`wallet.NftItems`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| items | Vector<wallet.NftItem> | — | — |  |
| next_offset | flags.0?string | flags.0 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| next_offset | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import WalletNftItems
```

Public access: `miniproto.raw.types.WalletNftItems`.

## Result family

[`wallet.NftItems`](https://edm115.github.io/miniproto/reference/telegram/types/results/wallet-nft-items.md)

## Relationships

- Result family: [`wallet.NftItems`](https://edm115.github.io/miniproto/reference/telegram/types/results/wallet-nft-items.md)
- Returned by: [`wallet.getNfts()`](https://edm115.github.io/miniproto/reference/telegram/functions/wallet/get-nfts.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
