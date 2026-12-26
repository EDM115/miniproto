---
title: "inputBusinessChatLink"
description: "Telegram type inputBusinessChatLink returning InputBusinessChatLink."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "inputBusinessChatLink"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x11679fa7"
---

## Signature

```tl
inputBusinessChatLink#11679fa7 flags:# message:string entities:flags.0?Vector<MessageEntity> title:flags.1?string = InputBusinessChatLink;
```

## Result type

`InputBusinessChatLink`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| message | string | — | — |  |
| entities | flags.0?Vector<MessageEntity> | flags.0 | — |  |
| title | flags.1?string | flags.1 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| entities | 0 | Controlled by `flags`; present when this bit is set. |
| title | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import InputBusinessChatLink
```

Public access: `miniproto.raw.types.InputBusinessChatLink`.

## Result family

[`InputBusinessChatLink`](/reference/telegram/types/results/input-business-chat-link/)

## Relationships

- Result family: [`InputBusinessChatLink`](/reference/telegram/types/results/input-business-chat-link/)
- Accepted by: [`account.createBusinessChatLink()`](/reference/telegram/functions/account/create-business-chat-link/), [`account.editBusinessChatLink()`](/reference/telegram/functions/account/edit-business-chat-link/)

[Schema sources](/reference/telegram/#provenance)
