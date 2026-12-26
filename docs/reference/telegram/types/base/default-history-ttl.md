---
title: "defaultHistoryTTL"
description: "Telegram type defaultHistoryTTL returning DefaultHistoryTTL."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "defaultHistoryTTL"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x43b46b20"
---

## Signature

```tl
defaultHistoryTTL#43b46b20 period:int = DefaultHistoryTTL;
```

## Result type

`DefaultHistoryTTL`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| period | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import DefaultHistoryTTL
```

Public access: `miniproto.raw.types.DefaultHistoryTTL`.

## Result family

[`DefaultHistoryTTL`](/reference/telegram/types/results/default-history-ttl/)

## Relationships

- Result family: [`DefaultHistoryTTL`](/reference/telegram/types/results/default-history-ttl/)
- Returned by: [`messages.getDefaultHistoryTTL()`](/reference/telegram/functions/messages/get-default-history-ttl/)

[Schema sources](/reference/telegram/#provenance)
