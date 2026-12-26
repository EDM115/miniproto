# tonConnectManifest

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/ton-connect-manifest/

## Signature

```tl
tonConnectManifest#12229264 flags:# url:string name:string icon:flags.0?WebDocument = TonConnectManifest;
```

## Result type

`TonConnectManifest`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| url | string | — | — |  |
| name | string | — | — |  |
| icon | flags.0?WebDocument | flags.0 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| icon | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import TonConnectManifest
```

Public access: `miniproto.raw.types.TonConnectManifest`.

## Result family

[`TonConnectManifest`](https://edm115.github.io/miniproto/reference/telegram/types/results/ton-connect-manifest.md)

## Relationships

- Result family: [`TonConnectManifest`](https://edm115.github.io/miniproto/reference/telegram/types/results/ton-connect-manifest.md)
- Accepted by: [`tonConnectSession`](https://edm115.github.io/miniproto/reference/telegram/types/base/ton-connect-session.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
