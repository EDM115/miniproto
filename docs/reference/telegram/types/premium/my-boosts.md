---
title: "premium.myBoosts"
description: "Telegram type premium.myBoosts returning premium.MyBoosts."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "premium.myBoosts"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "premium"
layer: 238
schema_source: "tdlib"
constructor_id: "0x9ae228e2"
---

## Signature

```tl
premium.myBoosts#9ae228e2 my_boosts:Vector<MyBoost> chats:Vector<Chat> users:Vector<User> = premium.MyBoosts;
```

## Result type

`premium.MyBoosts`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| my_boosts | Vector<MyBoost> | — | — |  |
| chats | Vector<Chat> | — | — |  |
| users | Vector<User> | — | — |  |

## Python binding

```python
from miniproto.raw.types import PremiumMyBoosts
```

Public access: `miniproto.raw.types.PremiumMyBoosts`.

## Result family

[`premium.MyBoosts`](/reference/telegram/types/results/premium-my-boosts/)

## Relationships

- Result family: [`premium.MyBoosts`](/reference/telegram/types/results/premium-my-boosts/)
- Returned by: [`premium.applyBoost()`](/reference/telegram/functions/premium/apply-boost/), [`premium.getMyBoosts()`](/reference/telegram/functions/premium/get-my-boosts/)

[Schema sources](/reference/telegram/#provenance)
