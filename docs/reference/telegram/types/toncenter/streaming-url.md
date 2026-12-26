---
title: "toncenter.streamingUrl"
description: "Telegram type toncenter.streamingUrl returning toncenter.StreamingUrl."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "toncenter.streamingUrl"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "toncenter"
layer: 238
schema_source: "tdlib"
constructor_id: "0x19887601"
---

## Signature

```tl
toncenter.streamingUrl#19887601 url:string expires:int = toncenter.StreamingUrl;
```

## Result type

`toncenter.StreamingUrl`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| url | string | — | — |  |
| expires | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import ToncenterStreamingUrl
```

Public access: `miniproto.raw.types.ToncenterStreamingUrl`.

## Result family

[`toncenter.StreamingUrl`](/reference/telegram/types/results/toncenter-streaming-url/)

## Relationships

- Result family: [`toncenter.StreamingUrl`](/reference/telegram/types/results/toncenter-streaming-url/)
- Returned by: [`toncenter.getStreamingUrl()`](/reference/telegram/functions/toncenter/get-streaming-url/)

[Schema sources](/reference/telegram/#provenance)
