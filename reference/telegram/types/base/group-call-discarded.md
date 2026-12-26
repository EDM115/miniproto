# groupCallDiscarded

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/group-call-discarded/

## Signature

```tl
groupCallDiscarded#7780bcb4 id:long access_hash:long duration:int = GroupCall;
```

## Result type

`GroupCall`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| id | long | — | — |  |
| access_hash | long | — | — |  |
| duration | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import GroupCallDiscarded
```

Public access: `miniproto.raw.types.GroupCallDiscarded`.

## Result family

[`GroupCall`](https://edm115.github.io/miniproto/reference/telegram/types/results/group-call.md)

## Relationships

- Result family: [`GroupCall`](https://edm115.github.io/miniproto/reference/telegram/types/results/group-call.md)
- Related constructors: [`groupCall`](https://edm115.github.io/miniproto/reference/telegram/types/base/group-call.md)
- Accepted by: [`phone.groupCall`](https://edm115.github.io/miniproto/reference/telegram/types/phone/group-call.md), [`updateGroupCall`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-group-call.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
