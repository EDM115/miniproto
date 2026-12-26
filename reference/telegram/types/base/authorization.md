# authorization

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/authorization/

## Signature

```tl
authorization#ad01d61d flags:# current:flags.0?true official_app:flags.1?true password_pending:flags.2?true encrypted_requests_disabled:flags.3?true call_requests_disabled:flags.4?true unconfirmed:flags.5?true hash:long device_model:string platform:string system_version:string api_id:int app_name:string app_version:string date_created:int date_active:int ip:string country:string region:string = Authorization;
```

## Result type

`Authorization`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| current | flags.0?true | flags.0 | — |  |
| official_app | flags.1?true | flags.1 | — |  |
| password_pending | flags.2?true | flags.2 | — |  |
| encrypted_requests_disabled | flags.3?true | flags.3 | — |  |
| call_requests_disabled | flags.4?true | flags.4 | — |  |
| unconfirmed | flags.5?true | flags.5 | — |  |
| hash | long | — | — |  |
| device_model | string | — | — |  |
| platform | string | — | — |  |
| system_version | string | — | — |  |
| api_id | int | — | — |  |
| app_name | string | — | — |  |
| app_version | string | — | — |  |
| date_created | int | — | — |  |
| date_active | int | — | — |  |
| ip | string | — | — |  |
| country | string | — | — |  |
| region | string | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| current | 0 | Controlled by `flags`; present when this bit is set. |
| official_app | 1 | Controlled by `flags`; present when this bit is set. |
| password_pending | 2 | Controlled by `flags`; present when this bit is set. |
| encrypted_requests_disabled | 3 | Controlled by `flags`; present when this bit is set. |
| call_requests_disabled | 4 | Controlled by `flags`; present when this bit is set. |
| unconfirmed | 5 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import Authorization
```

Public access: `miniproto.raw.types.Authorization`.

## Result family

[`Authorization`](https://edm115.github.io/miniproto/reference/telegram/types/results/authorization.md)

## Relationships

- Result family: [`Authorization`](https://edm115.github.io/miniproto/reference/telegram/types/results/authorization.md)
- Accepted by: [`account.authorizations`](https://edm115.github.io/miniproto/reference/telegram/types/account/authorizations.md)
- Returned by: [`auth.acceptLoginToken()`](https://edm115.github.io/miniproto/reference/telegram/functions/auth/accept-login-token.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
