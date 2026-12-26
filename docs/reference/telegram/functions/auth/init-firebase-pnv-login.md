---
title: "auth.initFirebasePnvLogin"
description: "Telegram function auth.initFirebasePnvLogin() returning auth.FirebasePnvIntent."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "auth.initFirebasePnvLogin"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "auth"
layer: 238
schema_source: "tdlib"
constructor_id: "0x644f15c0"
---

## Signature

```tl
auth.initFirebasePnvLogin#644f15c0 flags:# except_ids:flags.0?Vector<long> api_id:int api_hash:string = auth.FirebasePnvIntent;
```

## Result type

`auth.FirebasePnvIntent`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| except_ids | flags.0?Vector<long> | flags.0 | — |  |
| api_id | int | — | — |  |
| api_hash | string | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| except_ids | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.functions import AuthInitFirebasePnvLogin
```

Public access: `miniproto.raw.functions.AuthInitFirebasePnvLogin`.

## Result family

[`auth.FirebasePnvIntent`](/reference/telegram/types/results/auth-firebase-pnv-intent/)

## RPC errors

No RPC errors are mapped to this method by the pinned error database.

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`auth.FirebasePnvIntent`](/reference/telegram/types/results/auth-firebase-pnv-intent/)
Known selected constructors: [`auth.firebasePnvIntent`](/reference/telegram/types/auth/firebase-pnv-intent/)

[Schema sources](/reference/telegram/#provenance)
