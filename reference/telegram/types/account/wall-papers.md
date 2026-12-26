# account.wallPapers

Source: https://edm115.github.io/miniproto/reference/telegram/types/account/wall-papers/

## Signature

```tl
account.wallPapers#cdc3858c hash:long wallpapers:Vector<WallPaper> = account.WallPapers;
```

## Result type

`account.WallPapers`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| hash | long | — | — |  |
| wallpapers | Vector<WallPaper> | — | — |  |

## Python binding

```python
from miniproto.raw.types import AccountWallPapers
```

Public access: `miniproto.raw.types.AccountWallPapers`.

## Result family

[`account.WallPapers`](https://edm115.github.io/miniproto/reference/telegram/types/results/account-wall-papers.md)

## Relationships

- Result family: [`account.WallPapers`](https://edm115.github.io/miniproto/reference/telegram/types/results/account-wall-papers.md)
- Related constructors: [`account.wallPapersNotModified`](https://edm115.github.io/miniproto/reference/telegram/types/account/wall-papers-not-modified.md)
- Returned by: [`account.getWallPapers()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/get-wall-papers.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
