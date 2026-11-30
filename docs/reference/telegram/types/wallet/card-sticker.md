---
title: "wallet.cardSticker"
description: "Telegram type wallet.cardSticker returning wallet.CardSticker."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "wallet.cardSticker"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "wallet"
layer: 234
schema_source: "tdlib"
constructor_id: "0xf3010cba"
---

## Signature

```tl
wallet.cardSticker#f3010cba coordinates:MediaAreaCoordinates nft:wallet.NftItem = wallet.CardSticker;
```

## Result type

`wallet.CardSticker`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| coordinates | MediaAreaCoordinates | — | — |  |
| nft | wallet.NftItem | — | — |  |

## Python binding

```python
from miniproto.raw.types import WalletCardSticker
```

Public access: `miniproto.raw.types.WalletCardSticker`.

## Result family

[`wallet.CardSticker`](/reference/telegram/types/results/wallet-card-sticker/)

## Relationships

- Result family: [`wallet.CardSticker`](/reference/telegram/types/results/wallet-card-sticker/)
- Accepted by: [`wallet.card`](/reference/telegram/types/wallet/card/)

[Schema sources](/reference/telegram/#provenance)
