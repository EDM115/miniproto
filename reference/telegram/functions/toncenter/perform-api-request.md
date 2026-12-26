# toncenter.performApiRequest()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/toncenter/perform-api-request/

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

[`toncenter.ApiResponse`](https://edm115.github.io/miniproto/reference/telegram/types/results/toncenter-api-response.md)

## RPC errors

No RPC errors are mapped to this method by the pinned error database.

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`toncenter.ApiResponse`](https://edm115.github.io/miniproto/reference/telegram/types/results/toncenter-api-response.md)
Known selected constructors: [`toncenter.apiResponse`](https://edm115.github.io/miniproto/reference/telegram/types/toncenter/api-response.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
