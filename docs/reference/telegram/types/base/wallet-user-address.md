---
title: "walletUserAddress"
description: "Telegram type walletUserAddress returning WalletUserAddress."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "walletUserAddress"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0xfe78eecc"
---

## Signature

```tl
walletUserAddress#fe78eecc flags:# user_id:flags.0?long address:string public_key:bytes = WalletUserAddress;
```

## Result type

`WalletUserAddress`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| user_id | flags.0?long | flags.0 | — |  |
| address | string | — | — |  |
| public_key | bytes | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| user_id | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import WalletUserAddress
```

Public access: `miniproto.raw.types.WalletUserAddress`.

## Result family

[`WalletUserAddress`](/reference/telegram/types/results/wallet-user-address/)

## Relationships

- Result family: [`WalletUserAddress`](/reference/telegram/types/results/wallet-user-address/)
- Accepted by: [`wallet.userAddresses`](/reference/telegram/types/wallet/user-addresses/)

[Schema sources](/reference/telegram/#provenance)
