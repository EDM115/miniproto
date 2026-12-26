---
title: "help.premiumPromo"
description: "Telegram type help.premiumPromo returning help.PremiumPromo."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "help.premiumPromo"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "help"
layer: 238
schema_source: "tdlib"
constructor_id: "0x5334759c"
---

## Signature

```tl
help.premiumPromo#5334759c status_text:string status_entities:Vector<MessageEntity> video_sections:Vector<string> videos:Vector<Document> period_options:Vector<PremiumSubscriptionOption> users:Vector<User> = help.PremiumPromo;
```

## Result type

`help.PremiumPromo`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| status_text | string | — | — |  |
| status_entities | Vector<MessageEntity> | — | — |  |
| video_sections | Vector<string> | — | — |  |
| videos | Vector<Document> | — | — |  |
| period_options | Vector<PremiumSubscriptionOption> | — | — |  |
| users | Vector<User> | — | — |  |

## Python binding

```python
from miniproto.raw.types import HelpPremiumPromo
```

Public access: `miniproto.raw.types.HelpPremiumPromo`.

## Result family

[`help.PremiumPromo`](/reference/telegram/types/results/help-premium-promo/)

## Relationships

- Result family: [`help.PremiumPromo`](/reference/telegram/types/results/help-premium-promo/)
- Returned by: [`help.getPremiumPromo()`](/reference/telegram/functions/help/get-premium-promo/)

[Schema sources](/reference/telegram/#provenance)
