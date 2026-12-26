# auth.loggedOut

Source: https://edm115.github.io/miniproto/reference/telegram/types/auth/logged-out/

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

[`auth.LoggedOut`](https://edm115.github.io/miniproto/reference/telegram/types/results/auth-logged-out.md)

## Relationships

- Result family: [`auth.LoggedOut`](https://edm115.github.io/miniproto/reference/telegram/types/results/auth-logged-out.md)
- Returned by: [`auth.logOut()`](https://edm115.github.io/miniproto/reference/telegram/functions/auth/log-out.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
