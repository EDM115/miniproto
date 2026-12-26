# account.autoSaveSettings

Source: https://edm115.github.io/miniproto/reference/telegram/types/account/auto-save-settings/

## Signature

```tl
account.autoSaveSettings#4c3e069d users_settings:AutoSaveSettings chats_settings:AutoSaveSettings broadcasts_settings:AutoSaveSettings exceptions:Vector<AutoSaveException> chats:Vector<Chat> users:Vector<User> = account.AutoSaveSettings;
```

## Result type

`account.AutoSaveSettings`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| users_settings | AutoSaveSettings | — | — |  |
| chats_settings | AutoSaveSettings | — | — |  |
| broadcasts_settings | AutoSaveSettings | — | — |  |
| exceptions | Vector<AutoSaveException> | — | — |  |
| chats | Vector<Chat> | — | — |  |
| users | Vector<User> | — | — |  |

## Python binding

```python
from miniproto.raw.types import AccountAutoSaveSettings
```

Public access: `miniproto.raw.types.AccountAutoSaveSettings`.

## Result family

[`account.AutoSaveSettings`](https://edm115.github.io/miniproto/reference/telegram/types/results/account-auto-save-settings.md)

## Relationships

- Result family: [`account.AutoSaveSettings`](https://edm115.github.io/miniproto/reference/telegram/types/results/account-auto-save-settings.md)
- Returned by: [`account.getAutoSaveSettings()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/get-auto-save-settings.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
