---
title: "suggestedPost"
description: "Telegram type suggestedPost returning SuggestedPost."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "suggestedPost"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x0e8e37e5"
---

## Signature

```tl
suggestedPost#0e8e37e5 flags:# accepted:flags.1?true rejected:flags.2?true price:flags.3?StarsAmount schedule_date:flags.0?int = SuggestedPost;
```

## Result type

`SuggestedPost`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| accepted | flags.1?true | flags.1 | — |  |
| rejected | flags.2?true | flags.2 | — |  |
| price | flags.3?StarsAmount | flags.3 | — |  |
| schedule_date | flags.0?int | flags.0 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| accepted | 1 | Controlled by `flags`; present when this bit is set. |
| rejected | 2 | Controlled by `flags`; present when this bit is set. |
| price | 3 | Controlled by `flags`; present when this bit is set. |
| schedule_date | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import SuggestedPost
```

Public access: `miniproto.raw.types.SuggestedPost`.

## Result family

[`SuggestedPost`](/reference/telegram/types/results/suggested-post/)

## Relationships

- Result family: [`SuggestedPost`](/reference/telegram/types/results/suggested-post/)
- Accepted by: [`messages.forwardMessages()`](/reference/telegram/functions/messages/forward-messages/), [`messages.saveDraft()`](/reference/telegram/functions/messages/save-draft/), [`messages.sendMedia()`](/reference/telegram/functions/messages/send-media/), [`messages.sendMessage()`](/reference/telegram/functions/messages/send-message/), [`draftMessage`](/reference/telegram/types/base/draft-message/), [`message`](/reference/telegram/types/base/message/)

[Schema sources](/reference/telegram/#provenance)
