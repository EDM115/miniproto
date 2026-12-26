# webAuthorization

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/web-authorization/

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

[`WebAuthorization`](https://edm115.github.io/miniproto/reference/telegram/types/results/web-authorization.md)

## Relationships

- Result family: [`WebAuthorization`](https://edm115.github.io/miniproto/reference/telegram/types/results/web-authorization.md)
- Accepted by: [`account.webAuthorizations`](https://edm115.github.io/miniproto/reference/telegram/types/account/web-authorizations.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
