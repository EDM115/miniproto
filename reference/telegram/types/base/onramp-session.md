# onrampSession

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/onramp-session/

## Signature

```tl
onrampSession#d1e42e24 provider:string session_id:string url:string expires_date:int = OnrampSession;
```

## Result type

`OnrampSession`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| provider | string | — | — |  |
| session_id | string | — | — |  |
| url | string | — | — |  |
| expires_date | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import OnrampSession
```

Public access: `miniproto.raw.types.OnrampSession`.

## Result family

[`OnrampSession`](https://edm115.github.io/miniproto/reference/telegram/types/results/onramp-session.md)

## Relationships

- Result family: [`OnrampSession`](https://edm115.github.io/miniproto/reference/telegram/types/results/onramp-session.md)
- Returned by: [`payments.createOnrampSession()`](https://edm115.github.io/miniproto/reference/telegram/functions/payments/create-onramp-session.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
