# auth.initFirebasePnvLogin()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/auth/init-firebase-pnv-login/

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

[`auth.FirebasePnvIntent`](https://edm115.github.io/miniproto/reference/telegram/types/results/auth-firebase-pnv-intent.md)

## RPC errors

No RPC errors are mapped to this method by the pinned error database.

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`auth.FirebasePnvIntent`](https://edm115.github.io/miniproto/reference/telegram/types/results/auth-firebase-pnv-intent.md)
Known selected constructors: [`auth.firebasePnvIntent`](https://edm115.github.io/miniproto/reference/telegram/types/auth/firebase-pnv-intent.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
