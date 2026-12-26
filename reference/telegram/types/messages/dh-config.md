# messages.dhConfig

Source: https://edm115.github.io/miniproto/reference/telegram/types/messages/dh-config/

## Signature

```tl
messages.dhConfig#2c221edd g:int p:bytes version:int random:bytes = messages.DhConfig;
```

## Result type

`messages.DhConfig`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| g | int | — | — |  |
| p | bytes | — | — |  |
| version | int | — | — |  |
| random | bytes | — | — |  |

## Python binding

```python
from miniproto.raw.types import MessagesDhConfig
```

Public access: `miniproto.raw.types.MessagesDhConfig`.

## Result family

[`messages.DhConfig`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-dh-config.md)

## Relationships

- Result family: [`messages.DhConfig`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-dh-config.md)
- Related constructors: [`messages.dhConfigNotModified`](https://edm115.github.io/miniproto/reference/telegram/types/messages/dh-config-not-modified.md)
- Returned by: [`messages.getDhConfig()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-dh-config.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
