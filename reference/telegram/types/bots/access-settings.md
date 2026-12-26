# bots.accessSettings

Source: https://edm115.github.io/miniproto/reference/telegram/types/bots/access-settings/

## Signature

```tl
bots.accessSettings#dd1fbf93 flags:# restricted:flags.0?true add_users:flags.1?Vector<User> = bots.AccessSettings;
```

## Result type

`bots.AccessSettings`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| restricted | flags.0?true | flags.0 | — |  |
| add_users | flags.1?Vector<User> | flags.1 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| restricted | 0 | Controlled by `flags`; present when this bit is set. |
| add_users | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import BotsAccessSettings
```

Public access: `miniproto.raw.types.BotsAccessSettings`.

## Result family

[`bots.AccessSettings`](https://edm115.github.io/miniproto/reference/telegram/types/results/bots-access-settings.md)

## Relationships

- Result family: [`bots.AccessSettings`](https://edm115.github.io/miniproto/reference/telegram/types/results/bots-access-settings.md)
- Returned by: [`bots.getAccessSettings()`](https://edm115.github.io/miniproto/reference/telegram/functions/bots/get-access-settings.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
