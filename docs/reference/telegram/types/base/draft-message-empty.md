---
title: "draftMessageEmpty"
description: "Telegram type draftMessageEmpty returning DraftMessage."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "draftMessageEmpty"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x22c44bc8"
---

## Signature

```tl
draftMessageEmpty#22c44bc8 flags:# date:flags.0?int ai_style:flags.1?InputAiComposeStyle = DraftMessage;
```

## Result type

`DraftMessage`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| date | flags.0?int | flags.0 | — |  |
| ai_style | flags.1?InputAiComposeStyle | flags.1 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| date | 0 | Controlled by `flags`; present when this bit is set. |
| ai_style | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import DraftMessageEmpty
```

Public access: `miniproto.raw.types.DraftMessageEmpty`.

## Result family

[`DraftMessage`](/reference/telegram/types/results/draft-message/)

## Relationships

- Result family: [`DraftMessage`](/reference/telegram/types/results/draft-message/)
- Related constructors: [`draftMessage`](/reference/telegram/types/base/draft-message/)
- Accepted by: [`dialog`](/reference/telegram/types/base/dialog/), [`forumTopic`](/reference/telegram/types/base/forum-topic/), [`monoForumDialog`](/reference/telegram/types/base/mono-forum-dialog/), [`updateDraftMessage`](/reference/telegram/types/base/update-draft-message/)

[Schema sources](/reference/telegram/#provenance)
