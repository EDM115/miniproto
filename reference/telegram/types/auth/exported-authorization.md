# auth.exportedAuthorization

Source: https://edm115.github.io/miniproto/reference/telegram/types/auth/exported-authorization/

## Signature

```tl
auth.exportedAuthorization#b434e2b8 id:long bytes:bytes = auth.ExportedAuthorization;
```

## Result type

`auth.ExportedAuthorization`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| id | long | — | — |  |
| bytes | bytes | — | — |  |

## Python binding

```python
from miniproto.raw.types import AuthExportedAuthorization
```

Public access: `miniproto.raw.types.AuthExportedAuthorization`.

## Result family

[`auth.ExportedAuthorization`](https://edm115.github.io/miniproto/reference/telegram/types/results/auth-exported-authorization.md)

## Relationships

- Result family: [`auth.ExportedAuthorization`](https://edm115.github.io/miniproto/reference/telegram/types/results/auth-exported-authorization.md)
- Returned by: [`auth.exportAuthorization()`](https://edm115.github.io/miniproto/reference/telegram/functions/auth/export-authorization.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
