# botPreviewMedia

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/bot-preview-media/

## Signature

```tl
botPreviewMedia#23e91ba3 date:int media:MessageMedia = BotPreviewMedia;
```

## Result type

`BotPreviewMedia`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| date | int | — | — |  |
| media | MessageMedia | — | — |  |

## Python binding

```python
from miniproto.raw.types import BotPreviewMedia
```

Public access: `miniproto.raw.types.BotPreviewMedia`.

## Result family

[`BotPreviewMedia`](https://edm115.github.io/miniproto/reference/telegram/types/results/bot-preview-media.md)

## Relationships

- Result family: [`BotPreviewMedia`](https://edm115.github.io/miniproto/reference/telegram/types/results/bot-preview-media.md)
- Accepted by: [`bots.previewInfo`](https://edm115.github.io/miniproto/reference/telegram/types/bots/preview-info.md)
- Returned by: [`bots.addPreviewMedia()`](https://edm115.github.io/miniproto/reference/telegram/functions/bots/add-preview-media.md), [`bots.editPreviewMedia()`](https://edm115.github.io/miniproto/reference/telegram/functions/bots/edit-preview-media.md), [`bots.getPreviewMedias()`](https://edm115.github.io/miniproto/reference/telegram/functions/bots/get-preview-medias.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
