# wallet.card

Source: https://edm115.github.io/miniproto/reference/telegram/types/wallet/card/

## Signature

```tl
wallet.card#8ed043b1 flags:# stickers:flags.0?Vector<wallet.CardSticker> bg_nft_item:flags.1?wallet.NftItem address:string balance:long = wallet.Card;
```

## Result type

`wallet.Card`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| stickers | flags.0?Vector<wallet.CardSticker> | flags.0 | — |  |
| bg_nft_item | flags.1?wallet.NftItem | flags.1 | — |  |
| address | string | — | — |  |
| balance | long | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| stickers | 0 | Controlled by `flags`; present when this bit is set. |
| bg_nft_item | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import WalletCard
```

Public access: `miniproto.raw.types.WalletCard`.

## Result family

[`wallet.Card`](https://edm115.github.io/miniproto/reference/telegram/types/results/wallet-card.md)

## Relationships

- Result family: [`wallet.Card`](https://edm115.github.io/miniproto/reference/telegram/types/results/wallet-card.md)
- Accepted by: [`updateBotProfileWidgetQuery`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-bot-profile-widget-query.md), [`updateBotWidgetCopyQuery`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-bot-widget-copy-query.md), [`updateBotWidgetQuery`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-bot-widget-query.md), [`updateInlineBotWidgetQuery`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-inline-bot-widget-query.md), [`userFull`](https://edm115.github.io/miniproto/reference/telegram/types/base/user-full.md)
- Returned by: [`wallet.setCardStickers()`](https://edm115.github.io/miniproto/reference/telegram/functions/wallet/set-card-stickers.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
