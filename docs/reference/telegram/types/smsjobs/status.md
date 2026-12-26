---
title: "smsjobs.status"
description: "Telegram type smsjobs.status returning smsjobs.Status."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "smsjobs.status"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "smsjobs"
layer: 238
schema_source: "tdlib"
constructor_id: "0x2aee9191"
---

## Signature

```tl
smsjobs.status#2aee9191 flags:# allow_international:flags.0?true recent_sent:int recent_since:int recent_remains:int total_sent:int total_since:int last_gift_slug:flags.1?string terms_url:string = smsjobs.Status;
```

## Result type

`smsjobs.Status`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| allow_international | flags.0?true | flags.0 | — |  |
| recent_sent | int | — | — |  |
| recent_since | int | — | — |  |
| recent_remains | int | — | — |  |
| total_sent | int | — | — |  |
| total_since | int | — | — |  |
| last_gift_slug | flags.1?string | flags.1 | — |  |
| terms_url | string | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| allow_international | 0 | Controlled by `flags`; present when this bit is set. |
| last_gift_slug | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import SmsjobsStatus
```

Public access: `miniproto.raw.types.SmsjobsStatus`.

## Result family

[`smsjobs.Status`](/reference/telegram/types/results/smsjobs-status/)

## Relationships

- Result family: [`smsjobs.Status`](/reference/telegram/types/results/smsjobs-status/)
- Returned by: [`smsjobs.getStatus()`](/reference/telegram/functions/smsjobs/get-status/)

[Schema sources](/reference/telegram/#provenance)
