---
title: "chatPhoto"
description: "Telegram type chatPhoto returning ChatPhoto."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "chatPhoto"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x1c6e1c11"
---

## Signature

```tl
chatPhoto#1c6e1c11 flags:# has_video:flags.0?true photo_id:long stripped_thumb:flags.1?bytes dc_id:int = ChatPhoto;
```

## Result type

`ChatPhoto`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| has_video | flags.0?true | flags.0 | — |  |
| photo_id | long | — | — |  |
| stripped_thumb | flags.1?bytes | flags.1 | — |  |
| dc_id | int | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| has_video | 0 | Controlled by `flags`; present when this bit is set. |
| stripped_thumb | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import ChatPhoto
```

Public access: `miniproto.raw.types.ChatPhoto`.

## Result family

[`ChatPhoto`](/reference/telegram/types/results/chat-photo/)

## Relationships

- Result family: [`ChatPhoto`](/reference/telegram/types/results/chat-photo/)
- Related constructors: [`chatPhotoEmpty`](/reference/telegram/types/base/chat-photo-empty/)
- Accepted by: [`channel`](/reference/telegram/types/base/channel/), [`chat`](/reference/telegram/types/base/chat/), [`community`](/reference/telegram/types/base/community/), [`folder`](/reference/telegram/types/base/folder/)

[Schema sources](/reference/telegram/#provenance)
