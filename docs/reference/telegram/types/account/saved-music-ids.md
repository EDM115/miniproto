---
title: "account.savedMusicIds"
description: "Telegram type account.savedMusicIds returning account.SavedMusicIds."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "account.savedMusicIds"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "account"
layer: 238
schema_source: "tdlib"
constructor_id: "0x998d6636"
---

## Signature

```tl
account.savedMusicIds#998d6636 ids:Vector<long> = account.SavedMusicIds;
```

## Result type

`account.SavedMusicIds`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| ids | Vector<long> | — | — |  |

## Python binding

```python
from miniproto.raw.types import AccountSavedMusicIds
```

Public access: `miniproto.raw.types.AccountSavedMusicIds`.

## Result family

[`account.SavedMusicIds`](/reference/telegram/types/results/account-saved-music-ids/)

## Relationships

- Result family: [`account.SavedMusicIds`](/reference/telegram/types/results/account-saved-music-ids/)
- Related constructors: [`account.savedMusicIdsNotModified`](/reference/telegram/types/account/saved-music-ids-not-modified/)
- Returned by: [`account.getSavedMusicIds()`](/reference/telegram/functions/account/get-saved-music-ids/)

[Schema sources](/reference/telegram/#provenance)
