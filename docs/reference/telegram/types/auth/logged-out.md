---
title: "auth.loggedOut"
description: "Telegram type auth.loggedOut returning auth.LoggedOut."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "auth.loggedOut"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "auth"
layer: 238
schema_source: "tdlib"
constructor_id: "0xc3a2835f"
---

## Signature

```tl
auth.loggedOut#c3a2835f flags:# future_auth_token:flags.0?bytes = auth.LoggedOut;
```

## Result type

`auth.LoggedOut`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| future_auth_token | flags.0?bytes | flags.0 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| future_auth_token | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import AuthLoggedOut
```

Public access: `miniproto.raw.types.AuthLoggedOut`.

## Result family

[`auth.LoggedOut`](/reference/telegram/types/results/auth-logged-out/)

## Relationships

- Result family: [`auth.LoggedOut`](/reference/telegram/types/results/auth-logged-out/)
- Returned by: [`auth.logOut()`](/reference/telegram/functions/auth/log-out/)

[Schema sources](/reference/telegram/#provenance)
