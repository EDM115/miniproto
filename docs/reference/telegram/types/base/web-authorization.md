---
title: "webAuthorization"
description: "Telegram type webAuthorization returning WebAuthorization."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "webAuthorization"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0xa6f8f452"
---

## Signature

```tl
webAuthorization#a6f8f452 hash:long bot_id:long domain:string browser:string platform:string date_created:int date_active:int ip:string region:string = WebAuthorization;
```

## Result type

`WebAuthorization`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| hash | long | — | — |  |
| bot_id | long | — | — |  |
| domain | string | — | — |  |
| browser | string | — | — |  |
| platform | string | — | — |  |
| date_created | int | — | — |  |
| date_active | int | — | — |  |
| ip | string | — | — |  |
| region | string | — | — |  |

## Python binding

```python
from miniproto.raw.types import WebAuthorization
```

Public access: `miniproto.raw.types.WebAuthorization`.

## Result family

[`WebAuthorization`](/reference/telegram/types/results/web-authorization/)

## Relationships

- Result family: [`WebAuthorization`](/reference/telegram/types/results/web-authorization/)
- Accepted by: [`account.webAuthorizations`](/reference/telegram/types/account/web-authorizations/)

[Schema sources](/reference/telegram/#provenance)
