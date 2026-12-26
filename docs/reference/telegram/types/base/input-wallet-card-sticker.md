---
title: "inputWalletCardSticker"
description: "Telegram type inputWalletCardSticker returning InputWalletCardSticker."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "inputWalletCardSticker"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x57df45a7"
---

## Signature

```tl
inputWalletCardSticker#57df45a7 coordinates:MediaAreaCoordinates nft_address:string = InputWalletCardSticker;
```

## Result type

`InputWalletCardSticker`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| coordinates | MediaAreaCoordinates | — | — |  |
| nft_address | string | — | — |  |

## Python binding

```python
from miniproto.raw.types import InputWalletCardSticker
```

Public access: `miniproto.raw.types.InputWalletCardSticker`.

## Result family

[`InputWalletCardSticker`](/reference/telegram/types/results/input-wallet-card-sticker/)

## Relationships

- Result family: [`InputWalletCardSticker`](/reference/telegram/types/results/input-wallet-card-sticker/)
- Accepted by: [`wallet.setCardStickers()`](/reference/telegram/functions/wallet/set-card-stickers/)

[Schema sources](/reference/telegram/#provenance)
