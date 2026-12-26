---
title: "reactionsNotifySettings"
description: "Telegram type reactionsNotifySettings returning ReactionsNotifySettings."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "reactionsNotifySettings"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x71e4ea58"
---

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

[`ReactionsNotifySettings`](/reference/telegram/types/results/reactions-notify-settings/)

## Relationships

- Result family: [`ReactionsNotifySettings`](/reference/telegram/types/results/reactions-notify-settings/)
- Accepted by: [`account.setReactionsNotifySettings()`](/reference/telegram/functions/account/set-reactions-notify-settings/)
- Returned by: [`account.getReactionsNotifySettings()`](/reference/telegram/functions/account/get-reactions-notify-settings/), [`account.setReactionsNotifySettings()`](/reference/telegram/functions/account/set-reactions-notify-settings/)

[Schema sources](/reference/telegram/#provenance)
