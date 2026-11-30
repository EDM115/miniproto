---
title: "inputGameID"
description: "Telegram type inputGameID returning InputGame."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "inputGameID"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x032c3e77"
---

## Signature

```tl
inputGameID#032c3e77 id:long access_hash:long = InputGame;
```

## Result type

`InputGame`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| id | long | — | — |  |
| access_hash | long | — | — |  |

## Python binding

```python
from miniproto.raw.types import InputGameID
```

Public access: `miniproto.raw.types.InputGameID`.

## Result family

[`InputGame`](/reference/telegram/types/results/input-game/)

## Relationships

- Result family: [`InputGame`](/reference/telegram/types/results/input-game/)
- Related constructors: [`inputGameShortName`](/reference/telegram/types/base/input-game-short-name/)
- Accepted by: [`inputMediaGame`](/reference/telegram/types/base/input-media-game/)

[Schema sources](/reference/telegram/#provenance)
