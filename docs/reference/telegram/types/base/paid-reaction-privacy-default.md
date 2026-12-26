---
title: "paidReactionPrivacyDefault"
description: "Telegram type paidReactionPrivacyDefault returning PaidReactionPrivacy."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "paidReactionPrivacyDefault"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x206ad49e"
---

## Signature

```tl
paidReactionPrivacyDefault#206ad49e = PaidReactionPrivacy;
```

## Result type

`PaidReactionPrivacy`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| — | — | — | — | This declaration has no parameters. |

## Python binding

```python
from miniproto.raw.types import PaidReactionPrivacyDefault
```

Public access: `miniproto.raw.types.PaidReactionPrivacyDefault`.

## Result family

[`PaidReactionPrivacy`](/reference/telegram/types/results/paid-reaction-privacy/)

## Relationships

- Result family: [`PaidReactionPrivacy`](/reference/telegram/types/results/paid-reaction-privacy/)
- Related constructors: [`paidReactionPrivacyAnonymous`](/reference/telegram/types/base/paid-reaction-privacy-anonymous/), [`paidReactionPrivacyPeer`](/reference/telegram/types/base/paid-reaction-privacy-peer/)
- Accepted by: [`messages.sendPaidReaction()`](/reference/telegram/functions/messages/send-paid-reaction/), [`messages.togglePaidReactionPrivacy()`](/reference/telegram/functions/messages/toggle-paid-reaction-privacy/), [`updatePaidReactionPrivacy`](/reference/telegram/types/base/update-paid-reaction-privacy/)

[Schema sources](/reference/telegram/#provenance)
