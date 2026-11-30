---
title: "inputGameShortName"
description: "Telegram type inputGameShortName returning InputGame."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "inputGameShortName"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0xc331e80a"
---

## Signature

```tl
inputGameShortName#c331e80a bot_id:InputUser short_name:string = InputGame;
```

## Result type

`InputGame`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| bot_id | InputUser | — | — |  |
| short_name | string | — | — |  |

## Python binding

```python
from miniproto.raw.types import InputGameShortName
```

Public access: `miniproto.raw.types.InputGameShortName`.

## Result family

[`InputGame`](/reference/telegram/types/results/input-game/)

## Relationships

- Result family: [`InputGame`](/reference/telegram/types/results/input-game/)
- Related constructors: [`inputGameID`](/reference/telegram/types/base/input-game-id/)
- Accepted by: [`inputMediaGame`](/reference/telegram/types/base/input-media-game/)

[Schema sources](/reference/telegram/#provenance)
