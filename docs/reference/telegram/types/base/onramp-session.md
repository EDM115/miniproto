---
title: "onrampSession"
description: "Telegram type onrampSession returning OnrampSession."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "onrampSession"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0xd1e42e24"
---

## Signature

```tl
onrampSession#d1e42e24 provider:string session_id:string url:string expires_date:int = OnrampSession;
```

## Result type

`OnrampSession`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| provider | string | — | — |  |
| session_id | string | — | — |  |
| url | string | — | — |  |
| expires_date | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import OnrampSession
```

Public access: `miniproto.raw.types.OnrampSession`.

## Result family

[`OnrampSession`](/reference/telegram/types/results/onramp-session/)

## Relationships

- Result family: [`OnrampSession`](/reference/telegram/types/results/onramp-session/)
- Returned by: [`payments.createOnrampSession()`](/reference/telegram/functions/payments/create-onramp-session/)

[Schema sources](/reference/telegram/#provenance)
