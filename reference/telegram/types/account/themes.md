# account.themes

Source: https://edm115.github.io/miniproto/reference/telegram/types/account/themes/

## Signature

```tl
account.themes#9a3d8c6d hash:long themes:Vector<Theme> = account.Themes;
```

## Result type

`account.Themes`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| hash | long | — | — |  |
| themes | Vector<Theme> | — | — |  |

## Python binding

```python
from miniproto.raw.types import AccountThemes
```

Public access: `miniproto.raw.types.AccountThemes`.

## Result family

[`account.Themes`](https://edm115.github.io/miniproto/reference/telegram/types/results/account-themes.md)

## Relationships

- Result family: [`account.Themes`](https://edm115.github.io/miniproto/reference/telegram/types/results/account-themes.md)
- Related constructors: [`account.themesNotModified`](https://edm115.github.io/miniproto/reference/telegram/types/account/themes-not-modified.md)
- Returned by: [`account.getChatThemes()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/get-chat-themes.md), [`account.getThemes()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/get-themes.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
