---
title: "wallet.getNfts"
description: "Telegram function wallet.getNfts() returning wallet.NftItems."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "wallet.getNfts"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "wallet"
layer: 238
schema_source: "tdlib"
constructor_id: "0x8c12f3a4"
---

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

[`wallet.NftItems`](/reference/telegram/types/results/wallet-nft-items/)

## RPC errors

No RPC errors are mapped to this method by the pinned error database.

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`wallet.NftItems`](/reference/telegram/types/results/wallet-nft-items/)
Known selected constructors: [`wallet.nftItems`](/reference/telegram/types/wallet/nft-items/)

[Schema sources](/reference/telegram/#provenance)
