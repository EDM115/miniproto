---
title: "users.savedMusic"
description: "Telegram type users.savedMusic returning users.SavedMusic."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "users.savedMusic"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "users"
layer: 238
schema_source: "tdlib"
constructor_id: "0x34a2f297"
---

## Signature

```tl
users.savedMusic#34a2f297 count:int documents:Vector<Document> = users.SavedMusic;
```

## Result type

`users.SavedMusic`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| count | int | — | — |  |
| documents | Vector<Document> | — | — |  |

## Python binding

```python
from miniproto.raw.types import UsersSavedMusic
```

Public access: `miniproto.raw.types.UsersSavedMusic`.

## Result family

[`users.SavedMusic`](/reference/telegram/types/results/users-saved-music/)

## Relationships

- Result family: [`users.SavedMusic`](/reference/telegram/types/results/users-saved-music/)
- Related constructors: [`users.savedMusicNotModified`](/reference/telegram/types/users/saved-music-not-modified/)
- Returned by: [`users.getSavedMusic()`](/reference/telegram/functions/users/get-saved-music/), [`users.getSavedMusicByID()`](/reference/telegram/functions/users/get-saved-music-by-id/)

[Schema sources](/reference/telegram/#provenance)
