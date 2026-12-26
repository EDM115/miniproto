# messages.stickerSetInstallResultArchive

Source: https://edm115.github.io/miniproto/reference/telegram/types/messages/sticker-set-install-result-archive/

## Signature

```tl
messages.stickerSetInstallResultArchive#35e410a8 sets:Vector<StickerSetCovered> = messages.StickerSetInstallResult;
```

## Result type

`messages.StickerSetInstallResult`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| sets | Vector<StickerSetCovered> | — | — |  |

## Python binding

```python
from miniproto.raw.types import MessagesStickerSetInstallResultArchive
```

Public access: `miniproto.raw.types.MessagesStickerSetInstallResultArchive`.

## Result family

[`messages.StickerSetInstallResult`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-sticker-set-install-result.md)

## Relationships

- Result family: [`messages.StickerSetInstallResult`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-sticker-set-install-result.md)
- Related constructors: [`messages.stickerSetInstallResultSuccess`](https://edm115.github.io/miniproto/reference/telegram/types/messages/sticker-set-install-result-success.md)
- Returned by: [`messages.installStickerSet()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/install-sticker-set.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
