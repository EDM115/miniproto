---
title: "wallet.nftItems"
description: "Telegram type wallet.nftItems returning wallet.NftItems."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "wallet.nftItems"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "wallet"
layer: 238
schema_source: "tdlib"
constructor_id: "0x794d486f"
---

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

[`wallet.NftItems`](/reference/telegram/types/results/wallet-nft-items/)

## Relationships

- Result family: [`wallet.NftItems`](/reference/telegram/types/results/wallet-nft-items/)
- Returned by: [`wallet.getNfts()`](/reference/telegram/functions/wallet/get-nfts/)

[Schema sources](/reference/telegram/#provenance)
