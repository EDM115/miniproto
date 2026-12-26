# exportedContactToken

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/exported-contact-token/

## Signature

```tl
exportedContactToken#41bf109b url:string expires:int = ExportedContactToken;
```

## Result type

`ExportedContactToken`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| url | string | — | — |  |
| expires | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import ExportedContactToken
```

Public access: `miniproto.raw.types.ExportedContactToken`.

## Result family

[`ExportedContactToken`](https://edm115.github.io/miniproto/reference/telegram/types/results/exported-contact-token.md)

## Relationships

- Result family: [`ExportedContactToken`](https://edm115.github.io/miniproto/reference/telegram/types/results/exported-contact-token.md)
- Returned by: [`contacts.exportContactToken()`](https://edm115.github.io/miniproto/reference/telegram/functions/contacts/export-contact-token.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
