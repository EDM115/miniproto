---
title: "wallet.userAddresses"
description: "Telegram type wallet.userAddresses returning wallet.UserAddresses."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "wallet.userAddresses"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "wallet"
layer: 238
schema_source: "tdlib"
constructor_id: "0x928e7b55"
---

## Signature

```tl
wallet.userAddresses#928e7b55 addresses:Vector<WalletUserAddress> users:Vector<User> = wallet.UserAddresses;
```

## Result type

`wallet.UserAddresses`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| addresses | Vector<WalletUserAddress> | — | — |  |
| users | Vector<User> | — | — |  |

## Python binding

```python
from miniproto.raw.types import WalletUserAddresses
```

Public access: `miniproto.raw.types.WalletUserAddresses`.

## Result family

[`wallet.UserAddresses`](/reference/telegram/types/results/wallet-user-addresses/)

## Relationships

- Result family: [`wallet.UserAddresses`](/reference/telegram/types/results/wallet-user-addresses/)
- Returned by: [`wallet.getUserAddresses()`](/reference/telegram/functions/wallet/get-user-addresses/)

[Schema sources](/reference/telegram/#provenance)
