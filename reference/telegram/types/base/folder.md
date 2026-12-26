# folder

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/folder/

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

[`Folder`](https://edm115.github.io/miniproto/reference/telegram/types/results/folder.md)

## Relationships

- Result family: [`Folder`](https://edm115.github.io/miniproto/reference/telegram/types/results/folder.md)
- Accepted by: [`dialogFolder`](https://edm115.github.io/miniproto/reference/telegram/types/base/dialog-folder.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
