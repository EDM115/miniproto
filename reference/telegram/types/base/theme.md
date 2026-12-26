# theme

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/theme/

## Signature

```tl
theme#a00e67d6 flags:# creator:flags.0?true default:flags.1?true for_chat:flags.5?true id:long access_hash:long slug:string title:string document:flags.2?Document settings:flags.3?Vector<ThemeSettings> emoticon:flags.6?string installs_count:flags.4?int = Theme;
```

## Result type

`Theme`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| creator | flags.0?true | flags.0 | — |  |
| default | flags.1?true | flags.1 | — |  |
| for_chat | flags.5?true | flags.5 | — |  |
| id | long | — | — |  |
| access_hash | long | — | — |  |
| slug | string | — | — |  |
| title | string | — | — |  |
| document | flags.2?Document | flags.2 | — |  |
| settings | flags.3?Vector<ThemeSettings> | flags.3 | — |  |
| emoticon | flags.6?string | flags.6 | — |  |
| installs_count | flags.4?int | flags.4 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| creator | 0 | Controlled by `flags`; present when this bit is set. |
| default | 1 | Controlled by `flags`; present when this bit is set. |
| for_chat | 5 | Controlled by `flags`; present when this bit is set. |
| document | 2 | Controlled by `flags`; present when this bit is set. |
| settings | 3 | Controlled by `flags`; present when this bit is set. |
| emoticon | 6 | Controlled by `flags`; present when this bit is set. |
| installs_count | 4 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import Theme
```

Public access: `miniproto.raw.types.Theme`.

## Result family

[`Theme`](https://edm115.github.io/miniproto/reference/telegram/types/results/theme.md)

## Relationships

- Result family: [`Theme`](https://edm115.github.io/miniproto/reference/telegram/types/results/theme.md)
- Accepted by: [`account.themes`](https://edm115.github.io/miniproto/reference/telegram/types/account/themes.md), [`updateTheme`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-theme.md)
- Returned by: [`account.createTheme()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/create-theme.md), [`account.getTheme()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/get-theme.md), [`account.updateTheme()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/update-theme.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
