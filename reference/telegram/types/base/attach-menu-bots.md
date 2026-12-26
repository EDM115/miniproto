# attachMenuBots

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/attach-menu-bots/

## Signature

```tl
attachMenuBots#3c4301c0 hash:long bots:Vector<AttachMenuBot> users:Vector<User> = AttachMenuBots;
```

## Result type

`AttachMenuBots`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| hash | long | — | — |  |
| bots | Vector<AttachMenuBot> | — | — |  |
| users | Vector<User> | — | — |  |

## Python binding

```python
from miniproto.raw.types import AttachMenuBots
```

Public access: `miniproto.raw.types.AttachMenuBots`.

## Result family

[`AttachMenuBots`](https://edm115.github.io/miniproto/reference/telegram/types/results/attach-menu-bots.md)

## Relationships

- Result family: [`AttachMenuBots`](https://edm115.github.io/miniproto/reference/telegram/types/results/attach-menu-bots.md)
- Related constructors: [`attachMenuBotsNotModified`](https://edm115.github.io/miniproto/reference/telegram/types/base/attach-menu-bots-not-modified.md)
- Returned by: [`messages.getAttachMenuBots()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-attach-menu-bots.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
