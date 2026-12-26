# help.recentMeUrls

Source: https://edm115.github.io/miniproto/reference/telegram/types/help/recent-me-urls/

## Signature

```tl
help.recentMeUrls#0e0310d7 urls:Vector<RecentMeUrl> chats:Vector<Chat> users:Vector<User> = help.RecentMeUrls;
```

## Result type

`help.RecentMeUrls`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| urls | Vector<RecentMeUrl> | — | — |  |
| chats | Vector<Chat> | — | — |  |
| users | Vector<User> | — | — |  |

## Python binding

```python
from miniproto.raw.types import HelpRecentMeUrls
```

Public access: `miniproto.raw.types.HelpRecentMeUrls`.

## Result family

[`help.RecentMeUrls`](https://edm115.github.io/miniproto/reference/telegram/types/results/help-recent-me-urls.md)

## Relationships

- Result family: [`help.RecentMeUrls`](https://edm115.github.io/miniproto/reference/telegram/types/results/help-recent-me-urls.md)
- Returned by: [`help.getRecentMeUrls()`](https://edm115.github.io/miniproto/reference/telegram/functions/help/get-recent-me-urls.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
