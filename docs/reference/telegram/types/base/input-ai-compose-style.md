---
title: "inputAiComposeStyle"
description: "Telegram type inputAiComposeStyle returning InputAiComposeStyle."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "inputAiComposeStyle"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0xa82101f0"
---

## Signature

```tl
inputAiComposeStyle#a82101f0 flags:# emojify:flags.2?true proofread:flags.3?true tone:flags.0?InputAiComposeTone to_lang:flags.1?string = InputAiComposeStyle;
```

## Result type

`InputAiComposeStyle`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| emojify | flags.2?true | flags.2 | — |  |
| proofread | flags.3?true | flags.3 | — |  |
| tone | flags.0?InputAiComposeTone | flags.0 | — |  |
| to_lang | flags.1?string | flags.1 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| emojify | 2 | Controlled by `flags`; present when this bit is set. |
| proofread | 3 | Controlled by `flags`; present when this bit is set. |
| tone | 0 | Controlled by `flags`; present when this bit is set. |
| to_lang | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import InputAiComposeStyle
```

Public access: `miniproto.raw.types.InputAiComposeStyle`.

## Result family

[`InputAiComposeStyle`](/reference/telegram/types/results/input-ai-compose-style/)

## Relationships

- Result family: [`InputAiComposeStyle`](/reference/telegram/types/results/input-ai-compose-style/)
- Accepted by: [`aicompose.setChatStyle()`](/reference/telegram/functions/aicompose/set-chat-style/), [`draftMessage`](/reference/telegram/types/base/draft-message/), [`draftMessageEmpty`](/reference/telegram/types/base/draft-message-empty/)

[Schema sources](/reference/telegram/#provenance)
