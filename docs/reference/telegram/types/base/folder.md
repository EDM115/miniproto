---
title: "folder"
description: "Telegram type folder returning Folder."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "folder"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0xff544e65"
---

## Signature

```tl
folder#ff544e65 flags:# autofill_new_broadcasts:flags.0?true autofill_public_groups:flags.1?true autofill_new_correspondents:flags.2?true id:int title:string photo:flags.3?ChatPhoto = Folder;
```

## Result type

`Folder`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| autofill_new_broadcasts | flags.0?true | flags.0 | — |  |
| autofill_public_groups | flags.1?true | flags.1 | — |  |
| autofill_new_correspondents | flags.2?true | flags.2 | — |  |
| id | int | — | — |  |
| title | string | — | — |  |
| photo | flags.3?ChatPhoto | flags.3 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| autofill_new_broadcasts | 0 | Controlled by `flags`; present when this bit is set. |
| autofill_public_groups | 1 | Controlled by `flags`; present when this bit is set. |
| autofill_new_correspondents | 2 | Controlled by `flags`; present when this bit is set. |
| photo | 3 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import Folder
```

Public access: `miniproto.raw.types.Folder`.

## Result family

[`Folder`](/reference/telegram/types/results/folder/)

## Relationships

- Result family: [`Folder`](/reference/telegram/types/results/folder/)
- Accepted by: [`dialogFolder`](/reference/telegram/types/base/dialog-folder/)

[Schema sources](/reference/telegram/#provenance)
