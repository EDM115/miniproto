# reactionsNotifySettings

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/reactions-notify-settings/

## Signature

```tl
reactionsNotifySettings#71e4ea58 flags:# messages_notify_from:flags.0?ReactionNotificationsFrom stories_notify_from:flags.1?ReactionNotificationsFrom poll_votes_notify_from:flags.2?ReactionNotificationsFrom sound:NotificationSound show_previews:Bool = ReactionsNotifySettings;
```

## Result type

`ReactionsNotifySettings`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| messages_notify_from | flags.0?ReactionNotificationsFrom | flags.0 | — |  |
| stories_notify_from | flags.1?ReactionNotificationsFrom | flags.1 | — |  |
| poll_votes_notify_from | flags.2?ReactionNotificationsFrom | flags.2 | — |  |
| sound | NotificationSound | — | — |  |
| show_previews | Bool | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| messages_notify_from | 0 | Controlled by `flags`; present when this bit is set. |
| stories_notify_from | 1 | Controlled by `flags`; present when this bit is set. |
| poll_votes_notify_from | 2 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import ReactionsNotifySettings
```

Public access: `miniproto.raw.types.ReactionsNotifySettings`.

## Result family

[`ReactionsNotifySettings`](https://edm115.github.io/miniproto/reference/telegram/types/results/reactions-notify-settings.md)

## Relationships

- Result family: [`ReactionsNotifySettings`](https://edm115.github.io/miniproto/reference/telegram/types/results/reactions-notify-settings.md)
- Accepted by: [`account.setReactionsNotifySettings()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/set-reactions-notify-settings.md)
- Returned by: [`account.getReactionsNotifySettings()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/get-reactions-notify-settings.md), [`account.setReactionsNotifySettings()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/set-reactions-notify-settings.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
