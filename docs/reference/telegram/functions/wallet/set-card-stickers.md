---
title: "wallet.setCardStickers"
description: "Telegram function wallet.setCardStickers() returning wallet.Card."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "wallet.setCardStickers"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "wallet"
layer: 238
schema_source: "tdlib"
constructor_id: "0x068509ac"
---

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

[`wallet.Card`](/reference/telegram/types/results/wallet-card/)

## RPC errors

No RPC errors are mapped to this method by the pinned error database.

## Accepted types

[`InputWalletCardSticker`](/reference/telegram/types/results/input-wallet-card-sticker/)
Known selected constructors: [`inputWalletCardSticker`](/reference/telegram/types/base/input-wallet-card-sticker/)

## Returned types

[`wallet.Card`](/reference/telegram/types/results/wallet-card/)
Known selected constructors: [`wallet.card`](/reference/telegram/types/wallet/card/)

[Schema sources](/reference/telegram/#provenance)
