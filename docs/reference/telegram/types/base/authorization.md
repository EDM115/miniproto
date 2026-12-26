---
title: "authorization"
description: "Telegram type authorization returning Authorization."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "authorization"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0xad01d61d"
---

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

[`Authorization`](/reference/telegram/types/results/authorization/)

## Relationships

- Result family: [`Authorization`](/reference/telegram/types/results/authorization/)
- Accepted by: [`account.authorizations`](/reference/telegram/types/account/authorizations/)
- Returned by: [`auth.acceptLoginToken()`](/reference/telegram/functions/auth/accept-login-token/)

[Schema sources](/reference/telegram/#provenance)
