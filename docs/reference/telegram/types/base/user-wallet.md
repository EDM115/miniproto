---
title: "userWallet"
description: "Telegram type userWallet returning UserWallet."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "userWallet"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x454d2737"
---

## Signature

```tl
userWallet#454d2737 flags:# address:string balance:long public_key:flags.0?bytes state_init:flags.0?bytes = UserWallet;
```

## Result type

`UserWallet`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| address | string | — | — |  |
| balance | long | — | — |  |
| public_key | flags.0?bytes | flags.0 | — |  |
| state_init | flags.0?bytes | flags.0 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| public_key | 0 | Controlled by `flags`; present when this bit is set. |
| state_init | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import UserWallet
```

Public access: `miniproto.raw.types.UserWallet`.

## Result family

[`UserWallet`](/reference/telegram/types/results/user-wallet/)

## Relationships

- Result family: [`UserWallet`](/reference/telegram/types/results/user-wallet/)
- Accepted by: [`widgetQueryTypeSentTransaction`](/reference/telegram/types/base/widget-query-type-sent-transaction/), [`widgetQueryTypeSignData`](/reference/telegram/types/base/widget-query-type-sign-data/)

[Schema sources](/reference/telegram/#provenance)
