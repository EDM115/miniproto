---
title: "account.savedRingtones"
description: "Telegram type account.savedRingtones returning account.SavedRingtones."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "account.savedRingtones"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "account"
layer: 238
schema_source: "tdlib"
constructor_id: "0xc1e92cc5"
---

## Signature

```tl
account.savedRingtones#c1e92cc5 hash:long ringtones:Vector<Document> = account.SavedRingtones;
```

## Result type

`account.SavedRingtones`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| hash | long | — | — |  |
| ringtones | Vector<Document> | — | — |  |

## Python binding

```python
from miniproto.raw.types import AccountSavedRingtones
```

Public access: `miniproto.raw.types.AccountSavedRingtones`.

## Result family

[`account.SavedRingtones`](/reference/telegram/types/results/account-saved-ringtones/)

## Relationships

- Result family: [`account.SavedRingtones`](/reference/telegram/types/results/account-saved-ringtones/)
- Related constructors: [`account.savedRingtonesNotModified`](/reference/telegram/types/account/saved-ringtones-not-modified/)
- Returned by: [`account.getSavedRingtones()`](/reference/telegram/functions/account/get-saved-ringtones/)

[Schema sources](/reference/telegram/#provenance)
