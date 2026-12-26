# exportedNoPaidMessagesToken

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/exported-no-paid-messages-token/

## Signature

```tl
exportedNoPaidMessagesToken#695dd042 flags:# token:string url:string expires:flags.0?int = ExportedNoPaidMessagesToken;
```

## Result type

`ExportedNoPaidMessagesToken`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| token | string | — | — |  |
| url | string | — | — |  |
| expires | flags.0?int | flags.0 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| expires | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import ExportedNoPaidMessagesToken
```

Public access: `miniproto.raw.types.ExportedNoPaidMessagesToken`.

## Result family

[`ExportedNoPaidMessagesToken`](https://edm115.github.io/miniproto/reference/telegram/types/results/exported-no-paid-messages-token.md)

## Relationships

- Result family: [`ExportedNoPaidMessagesToken`](https://edm115.github.io/miniproto/reference/telegram/types/results/exported-no-paid-messages-token.md)
- Returned by: [`contacts.exportNoPaidMessagesToken()`](https://edm115.github.io/miniproto/reference/telegram/functions/contacts/export-no-paid-messages-token.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
