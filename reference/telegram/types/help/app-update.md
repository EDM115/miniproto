# help.appUpdate

Source: https://edm115.github.io/miniproto/reference/telegram/types/help/app-update/

## Signature

```tl
help.appUpdate#ccbbce30 flags:# can_not_skip:flags.0?true id:int version:string text:string entities:Vector<MessageEntity> document:flags.1?Document url:flags.2?string sticker:flags.3?Document = help.AppUpdate;
```

## Result type

`help.AppUpdate`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| can_not_skip | flags.0?true | flags.0 | — |  |
| id | int | — | — |  |
| version | string | — | — |  |
| text | string | — | — |  |
| entities | Vector<MessageEntity> | — | — |  |
| document | flags.1?Document | flags.1 | — |  |
| url | flags.2?string | flags.2 | — |  |
| sticker | flags.3?Document | flags.3 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| can_not_skip | 0 | Controlled by `flags`; present when this bit is set. |
| document | 1 | Controlled by `flags`; present when this bit is set. |
| url | 2 | Controlled by `flags`; present when this bit is set. |
| sticker | 3 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import HelpAppUpdate
```

Public access: `miniproto.raw.types.HelpAppUpdate`.

## Result family

[`help.AppUpdate`](https://edm115.github.io/miniproto/reference/telegram/types/results/help-app-update.md)

## Relationships

- Result family: [`help.AppUpdate`](https://edm115.github.io/miniproto/reference/telegram/types/results/help-app-update.md)
- Related constructors: [`help.noAppUpdate`](https://edm115.github.io/miniproto/reference/telegram/types/help/no-app-update.md)
- Returned by: [`help.getAppUpdate()`](https://edm115.github.io/miniproto/reference/telegram/functions/help/get-app-update.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
