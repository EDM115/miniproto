# smsjobs.status

Source: https://edm115.github.io/miniproto/reference/telegram/types/smsjobs/status/

## Signature

```tl
smsjobs.status#2aee9191 flags:# allow_international:flags.0?true recent_sent:int recent_since:int recent_remains:int total_sent:int total_since:int last_gift_slug:flags.1?string terms_url:string = smsjobs.Status;
```

## Result type

`smsjobs.Status`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| allow_international | flags.0?true | flags.0 | — |  |
| recent_sent | int | — | — |  |
| recent_since | int | — | — |  |
| recent_remains | int | — | — |  |
| total_sent | int | — | — |  |
| total_since | int | — | — |  |
| last_gift_slug | flags.1?string | flags.1 | — |  |
| terms_url | string | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| allow_international | 0 | Controlled by `flags`; present when this bit is set. |
| last_gift_slug | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import SmsjobsStatus
```

Public access: `miniproto.raw.types.SmsjobsStatus`.

## Result family

[`smsjobs.Status`](https://edm115.github.io/miniproto/reference/telegram/types/results/smsjobs-status.md)

## Relationships

- Result family: [`smsjobs.Status`](https://edm115.github.io/miniproto/reference/telegram/types/results/smsjobs-status.md)
- Returned by: [`smsjobs.getStatus()`](https://edm115.github.io/miniproto/reference/telegram/functions/smsjobs/get-status.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
