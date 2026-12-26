---
title: "account.wallPapers"
description: "Telegram type account.wallPapers returning account.WallPapers."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "account.wallPapers"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "account"
layer: 238
schema_source: "tdlib"
constructor_id: "0xcdc3858c"
---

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

[`account.WallPapers`](/reference/telegram/types/results/account-wall-papers/)

## Relationships

- Result family: [`account.WallPapers`](/reference/telegram/types/results/account-wall-papers/)
- Related constructors: [`account.wallPapersNotModified`](/reference/telegram/types/account/wall-papers-not-modified/)
- Returned by: [`account.getWallPapers()`](/reference/telegram/functions/account/get-wall-papers/)

[Schema sources](/reference/telegram/#provenance)
