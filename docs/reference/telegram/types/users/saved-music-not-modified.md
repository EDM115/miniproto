---
title: "users.savedMusicNotModified"
description: "Telegram type users.savedMusicNotModified returning users.SavedMusic."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "users.savedMusicNotModified"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "users"
layer: 238
schema_source: "tdlib"
constructor_id: "0xe3878aa4"
---

## Signature

```tl
users.savedMusicNotModified#e3878aa4 count:int = users.SavedMusic;
```

## Result type

`users.SavedMusic`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| count | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import UsersSavedMusicNotModified
```

Public access: `miniproto.raw.types.UsersSavedMusicNotModified`.

## Result family

[`users.SavedMusic`](/reference/telegram/types/results/users-saved-music/)

## Relationships

- Result family: [`users.SavedMusic`](/reference/telegram/types/results/users-saved-music/)
- Related constructors: [`users.savedMusic`](/reference/telegram/types/users/saved-music/)
- Returned by: [`users.getSavedMusic()`](/reference/telegram/functions/users/get-saved-music/), [`users.getSavedMusicByID()`](/reference/telegram/functions/users/get-saved-music-by-id/)

[Schema sources](/reference/telegram/#provenance)
