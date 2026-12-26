---
title: "toncenter.performApiRequest"
description: "Telegram function toncenter.performApiRequest() returning toncenter.ApiResponse."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "toncenter.performApiRequest"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "toncenter"
layer: 238
schema_source: "tdlib"
constructor_id: "0x8d7bdd61"
---

## Signature

```tl
toncenter.performApiRequest#8d7bdd61 flags:# post:flags.0?true endpoint:string query:flags.1?string payload:flags.2?string = toncenter.ApiResponse;
```

## Result type

`toncenter.ApiResponse`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| post | flags.0?true | flags.0 | — |  |
| endpoint | string | — | — |  |
| query | flags.1?string | flags.1 | — |  |
| payload | flags.2?string | flags.2 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| post | 0 | Controlled by `flags`; present when this bit is set. |
| query | 1 | Controlled by `flags`; present when this bit is set. |
| payload | 2 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.functions import ToncenterPerformApiRequest
```

Public access: `miniproto.raw.functions.ToncenterPerformApiRequest`.

## Result family

[`toncenter.ApiResponse`](/reference/telegram/types/results/toncenter-api-response/)

## RPC errors

No RPC errors are mapped to this method by the pinned error database.

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`toncenter.ApiResponse`](/reference/telegram/types/results/toncenter-api-response/)
Known selected constructors: [`toncenter.apiResponse`](/reference/telegram/types/toncenter/api-response/)

[Schema sources](/reference/telegram/#provenance)
