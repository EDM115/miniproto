# wallet.nftItem

Source: https://edm115.github.io/miniproto/reference/telegram/types/wallet/nft-item/

## Signature

```tl
wallet.nftItem#173dfaf3 flags:# collection_address:flags.0?string address:string owner_address:string index:string name:flags.1?string description:flags.2?string image:flags.3?WebDocument image_small:flags.4?WebDocument content_url:flags.5?WebDocument lottie:flags.6?WebDocument attributes:flags.7?Vector<wallet.NftAttribute> extra:flags.8?DataJSON gift:flags.9?StarGift = wallet.NftItem;
```

## Result type

`wallet.NftItem`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| collection_address | flags.0?string | flags.0 | — |  |
| address | string | — | — |  |
| owner_address | string | — | — |  |
| index | string | — | — |  |
| name | flags.1?string | flags.1 | — |  |
| description | flags.2?string | flags.2 | — |  |
| image | flags.3?WebDocument | flags.3 | — |  |
| image_small | flags.4?WebDocument | flags.4 | — |  |
| content_url | flags.5?WebDocument | flags.5 | — |  |
| lottie | flags.6?WebDocument | flags.6 | — |  |
| attributes | flags.7?Vector<wallet.NftAttribute> | flags.7 | — |  |
| extra | flags.8?DataJSON | flags.8 | — |  |
| gift | flags.9?StarGift | flags.9 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| collection_address | 0 | Controlled by `flags`; present when this bit is set. |
| name | 1 | Controlled by `flags`; present when this bit is set. |
| description | 2 | Controlled by `flags`; present when this bit is set. |
| image | 3 | Controlled by `flags`; present when this bit is set. |
| image_small | 4 | Controlled by `flags`; present when this bit is set. |
| content_url | 5 | Controlled by `flags`; present when this bit is set. |
| lottie | 6 | Controlled by `flags`; present when this bit is set. |
| attributes | 7 | Controlled by `flags`; present when this bit is set. |
| extra | 8 | Controlled by `flags`; present when this bit is set. |
| gift | 9 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import WalletNftItem
```

Public access: `miniproto.raw.types.WalletNftItem`.

## Result family

[`wallet.NftItem`](https://edm115.github.io/miniproto/reference/telegram/types/results/wallet-nft-item.md)

## Relationships

- Result family: [`wallet.NftItem`](https://edm115.github.io/miniproto/reference/telegram/types/results/wallet-nft-item.md)
- Accepted by: [`wallet.card`](https://edm115.github.io/miniproto/reference/telegram/types/wallet/card.md), [`wallet.cardSticker`](https://edm115.github.io/miniproto/reference/telegram/types/wallet/card-sticker.md), [`wallet.nftItems`](https://edm115.github.io/miniproto/reference/telegram/types/wallet/nft-items.md), [`walletTransaction`](https://edm115.github.io/miniproto/reference/telegram/types/base/wallet-transaction.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
