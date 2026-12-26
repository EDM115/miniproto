# messages.dialogFilters

Source: https://edm115.github.io/miniproto/reference/telegram/types/messages/dialog-filters/

## Signature

```tl
messages.dialogFilters#2ad93719 flags:# tags_enabled:flags.0?true filters:Vector<DialogFilter> = messages.DialogFilters;
```

## Result type

`messages.DialogFilters`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| tags_enabled | flags.0?true | flags.0 | — |  |
| filters | Vector<DialogFilter> | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| tags_enabled | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import MessagesDialogFilters
```

Public access: `miniproto.raw.types.MessagesDialogFilters`.

## Result family

[`messages.DialogFilters`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-dialog-filters.md)

## Relationships

- Result family: [`messages.DialogFilters`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-dialog-filters.md)
- Returned by: [`messages.getDialogFilters()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-dialog-filters.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
