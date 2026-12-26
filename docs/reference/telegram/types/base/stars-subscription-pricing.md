---
title: "starsSubscriptionPricing"
description: "Telegram type starsSubscriptionPricing returning StarsSubscriptionPricing."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "starsSubscriptionPricing"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x05416d58"
---

## Signature

```tl
starsSubscriptionPricing#05416d58 period:int amount:long = StarsSubscriptionPricing;
```

## Result type

`StarsSubscriptionPricing`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| period | int | — | — |  |
| amount | long | — | — |  |

## Python binding

```python
from miniproto.raw.types import StarsSubscriptionPricing
```

Public access: `miniproto.raw.types.StarsSubscriptionPricing`.

## Result family

[`StarsSubscriptionPricing`](/reference/telegram/types/results/stars-subscription-pricing/)

## Relationships

- Result family: [`StarsSubscriptionPricing`](/reference/telegram/types/results/stars-subscription-pricing/)
- Accepted by: [`messages.exportChatInvite()`](/reference/telegram/functions/messages/export-chat-invite/), [`chatInvite`](/reference/telegram/types/base/chat-invite/), [`chatInviteExported`](/reference/telegram/types/base/chat-invite-exported/), [`starsSubscription`](/reference/telegram/types/base/stars-subscription/)

[Schema sources](/reference/telegram/#provenance)
