# help.deepLinkInfo

Source: https://edm115.github.io/miniproto/reference/telegram/types/help/deep-link-info/

## Signature

```tl
help.deepLinkInfo#6a4ee832 flags:# update_app:flags.0?true message:string entities:flags.1?Vector<MessageEntity> = help.DeepLinkInfo;
```

## Result type

`help.DeepLinkInfo`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| update_app | flags.0?true | flags.0 | — |  |
| message | string | — | — |  |
| entities | flags.1?Vector<MessageEntity> | flags.1 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| update_app | 0 | Controlled by `flags`; present when this bit is set. |
| entities | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import HelpDeepLinkInfo
```

Public access: `miniproto.raw.types.HelpDeepLinkInfo`.

## Result family

[`help.DeepLinkInfo`](https://edm115.github.io/miniproto/reference/telegram/types/results/help-deep-link-info.md)

## Relationships

- Result family: [`help.DeepLinkInfo`](https://edm115.github.io/miniproto/reference/telegram/types/results/help-deep-link-info.md)
- Related constructors: [`help.deepLinkInfoEmpty`](https://edm115.github.io/miniproto/reference/telegram/types/help/deep-link-info-empty.md)
- Returned by: [`help.getDeepLinkInfo()`](https://edm115.github.io/miniproto/reference/telegram/functions/help/get-deep-link-info.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
