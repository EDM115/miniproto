---
title: "pendingSuggestion"
description: "Telegram type pendingSuggestion returning PendingSuggestion."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "pendingSuggestion"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0xe7e82e12"
---

## Signature

```tl
pendingSuggestion#e7e82e12 suggestion:string title:TextWithEntities description:TextWithEntities url:string = PendingSuggestion;
```

## Result type

`PendingSuggestion`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| suggestion | string | — | — |  |
| title | TextWithEntities | — | — |  |
| description | TextWithEntities | — | — |  |
| url | string | — | — |  |

## Python binding

```python
from miniproto.raw.types import PendingSuggestion
```

Public access: `miniproto.raw.types.PendingSuggestion`.

## Result family

[`PendingSuggestion`](/reference/telegram/types/results/pending-suggestion/)

## Relationships

- Result family: [`PendingSuggestion`](/reference/telegram/types/results/pending-suggestion/)
- Accepted by: [`help.promoData`](/reference/telegram/types/help/promo-data/)

[Schema sources](/reference/telegram/#provenance)
