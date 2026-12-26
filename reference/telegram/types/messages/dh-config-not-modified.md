# messages.dhConfigNotModified

Source: https://edm115.github.io/miniproto/reference/telegram/types/messages/dh-config-not-modified/

## Signature

```tl
messages.dhConfigNotModified#c0e24635 random:bytes = messages.DhConfig;
```

## Result type

`messages.DhConfig`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| random | bytes | — | — |  |

## Python binding

```python
from miniproto.raw.types import MessagesDhConfigNotModified
```

Public access: `miniproto.raw.types.MessagesDhConfigNotModified`.

## Result family

[`messages.DhConfig`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-dh-config.md)

## Relationships

- Result family: [`messages.DhConfig`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-dh-config.md)
- Related constructors: [`messages.dhConfig`](https://edm115.github.io/miniproto/reference/telegram/types/messages/dh-config.md)
- Returned by: [`messages.getDhConfig()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-dh-config.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
