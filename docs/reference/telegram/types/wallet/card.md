---
title: "wallet.card"
description: "Telegram type wallet.card returning wallet.Card."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "wallet.card"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "wallet"
layer: 238
schema_source: "tdlib"
constructor_id: "0x8ed043b1"
---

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

[`wallet.Card`](/reference/telegram/types/results/wallet-card/)

## Relationships

- Result family: [`wallet.Card`](/reference/telegram/types/results/wallet-card/)
- Accepted by: [`updateBotProfileWidgetQuery`](/reference/telegram/types/base/update-bot-profile-widget-query/), [`updateBotWidgetCopyQuery`](/reference/telegram/types/base/update-bot-widget-copy-query/), [`updateBotWidgetQuery`](/reference/telegram/types/base/update-bot-widget-query/), [`updateInlineBotWidgetQuery`](/reference/telegram/types/base/update-inline-bot-widget-query/), [`userFull`](/reference/telegram/types/base/user-full/)
- Returned by: [`wallet.setCardStickers()`](/reference/telegram/functions/wallet/set-card-stickers/)

[Schema sources](/reference/telegram/#provenance)
