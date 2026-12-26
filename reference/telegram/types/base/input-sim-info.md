# inputSimInfo

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/input-sim-info/

## Signature

```tl
inputSimInfo#aa73cfff flags:# ambiguous:flags.1?true subscription_id:flags.0?int carrier:flags.2?string ios_token:flags.3?string = InputSimInfo;
```

## Result type

`InputSimInfo`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| ambiguous | flags.1?true | flags.1 | — |  |
| subscription_id | flags.0?int | flags.0 | — |  |
| carrier | flags.2?string | flags.2 | — |  |
| ios_token | flags.3?string | flags.3 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| ambiguous | 1 | Controlled by `flags`; present when this bit is set. |
| subscription_id | 0 | Controlled by `flags`; present when this bit is set. |
| carrier | 2 | Controlled by `flags`; present when this bit is set. |
| ios_token | 3 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import InputSimInfo
```

Public access: `miniproto.raw.types.InputSimInfo`.

## Result family

[`InputSimInfo`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-sim-info.md)

## Relationships

- Result family: [`InputSimInfo`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-sim-info.md)
- Accepted by: [`inputSimBindDiagnosticEvent`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-sim-bind-diagnostic-event.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
