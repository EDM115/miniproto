# inputAppEvent

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/input-app-event/

## Signature

```tl
inputAppEvent#1d1b1245 time:double type:string peer:long data:JSONValue = InputAppEvent;
```

## Result type

`InputAppEvent`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| time | double | — | — |  |
| type | string | — | — |  |
| peer | long | — | — |  |
| data | JSONValue | — | — |  |

## Python binding

```python
from miniproto.raw.types import InputAppEvent
```

Public access: `miniproto.raw.types.InputAppEvent`.

## Result family

[`InputAppEvent`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-app-event.md)

## Relationships

- Result family: [`InputAppEvent`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-app-event.md)
- Accepted by: [`help.saveAppLog()`](https://edm115.github.io/miniproto/reference/telegram/functions/help/save-app-log.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
