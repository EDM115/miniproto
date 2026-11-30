---
title: "autoSaveException"
description: "Telegram type autoSaveException returning AutoSaveException."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "autoSaveException"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x81602d47"
---

## Signature

```tl
autoSaveException#81602d47 peer:Peer settings:AutoSaveSettings = AutoSaveException;
```

## Result type

`AutoSaveException`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| peer | Peer | — | — |  |
| settings | AutoSaveSettings | — | — |  |

## Python binding

```python
from miniproto.raw.types import AutoSaveException
```

Public access: `miniproto.raw.types.AutoSaveException`.

## Result family

[`AutoSaveException`](/reference/telegram/types/results/auto-save-exception/)

## Relationships

- Result family: [`AutoSaveException`](/reference/telegram/types/results/auto-save-exception/)
- Accepted by: [`account.autoSaveSettings`](/reference/telegram/types/account/auto-save-settings/)

[Schema sources](/reference/telegram/#provenance)
