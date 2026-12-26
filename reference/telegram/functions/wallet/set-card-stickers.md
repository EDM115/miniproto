# wallet.setCardStickers()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/wallet/set-card-stickers/

## Signature

```tl
wallet.setCardStickers#068509ac flags:# stickers:Vector<InputWalletCardSticker> bg_nft_address:flags.0?string = wallet.Card;
```

## Result type

`wallet.Card`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| stickers | Vector<InputWalletCardSticker> | — | — |  |
| bg_nft_address | flags.0?string | flags.0 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| bg_nft_address | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.functions import WalletSetCardStickers
```

Public access: `miniproto.raw.functions.WalletSetCardStickers`.

## Result family

[`wallet.Card`](https://edm115.github.io/miniproto/reference/telegram/types/results/wallet-card.md)

## RPC errors

No RPC errors are mapped to this method by the pinned error database.

## Accepted types

[`InputWalletCardSticker`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-wallet-card-sticker.md)
Known selected constructors: [`inputWalletCardSticker`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-wallet-card-sticker.md)

## Returned types

[`wallet.Card`](https://edm115.github.io/miniproto/reference/telegram/types/results/wallet-card.md)
Known selected constructors: [`wallet.card`](https://edm115.github.io/miniproto/reference/telegram/types/wallet/card.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
