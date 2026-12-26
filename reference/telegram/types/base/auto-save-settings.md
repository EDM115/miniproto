# autoSaveSettings

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/auto-save-settings/

## Signature

```tl
autoSaveSettings#c84834ce flags:# photos:flags.0?true videos:flags.1?true video_max_size:flags.2?long = AutoSaveSettings;
```

## Result type

`AutoSaveSettings`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| photos | flags.0?true | flags.0 | — |  |
| videos | flags.1?true | flags.1 | — |  |
| video_max_size | flags.2?long | flags.2 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| photos | 0 | Controlled by `flags`; present when this bit is set. |
| videos | 1 | Controlled by `flags`; present when this bit is set. |
| video_max_size | 2 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import AutoSaveSettings
```

Public access: `miniproto.raw.types.AutoSaveSettings`.

## Result family

[`AutoSaveSettings`](https://edm115.github.io/miniproto/reference/telegram/types/results/auto-save-settings.md)

## Relationships

- Result family: [`AutoSaveSettings`](https://edm115.github.io/miniproto/reference/telegram/types/results/auto-save-settings.md)
- Accepted by: [`account.saveAutoSaveSettings()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/save-auto-save-settings.md), [`account.autoSaveSettings`](https://edm115.github.io/miniproto/reference/telegram/types/account/auto-save-settings.md), [`autoSaveException`](https://edm115.github.io/miniproto/reference/telegram/types/base/auto-save-exception.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
