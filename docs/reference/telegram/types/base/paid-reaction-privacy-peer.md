---
title: "paidReactionPrivacyPeer"
description: "Telegram type paidReactionPrivacyPeer returning PaidReactionPrivacy."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "paidReactionPrivacyPeer"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0xdc6cfcf0"
---

## Signature

```tl
paidReactionPrivacyPeer#dc6cfcf0 peer:InputPeer = PaidReactionPrivacy;
```

## Result type

`PaidReactionPrivacy`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| peer | InputPeer | — | — |  |

## Python binding

```python
from miniproto.raw.types import PaidReactionPrivacyPeer
```

Public access: `miniproto.raw.types.PaidReactionPrivacyPeer`.

## Result family

[`PaidReactionPrivacy`](/reference/telegram/types/results/paid-reaction-privacy/)

## Relationships

- Result family: [`PaidReactionPrivacy`](/reference/telegram/types/results/paid-reaction-privacy/)
- Related constructors: [`paidReactionPrivacyAnonymous`](/reference/telegram/types/base/paid-reaction-privacy-anonymous/), [`paidReactionPrivacyDefault`](/reference/telegram/types/base/paid-reaction-privacy-default/)
- Accepted by: [`messages.sendPaidReaction()`](/reference/telegram/functions/messages/send-paid-reaction/), [`messages.togglePaidReactionPrivacy()`](/reference/telegram/functions/messages/toggle-paid-reaction-privacy/), [`updatePaidReactionPrivacy`](/reference/telegram/types/base/update-paid-reaction-privacy/)

[Schema sources](/reference/telegram/#provenance)
