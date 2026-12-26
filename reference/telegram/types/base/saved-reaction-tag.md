# savedReactionTag

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/saved-reaction-tag/

## Signature

```tl
savedReactionTag#cb6ff828 flags:# reaction:Reaction title:flags.0?string count:int = SavedReactionTag;
```

## Result type

`SavedReactionTag`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| reaction | Reaction | — | — |  |
| title | flags.0?string | flags.0 | — |  |
| count | int | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| title | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import SavedReactionTag
```

Public access: `miniproto.raw.types.SavedReactionTag`.

## Result family

[`SavedReactionTag`](https://edm115.github.io/miniproto/reference/telegram/types/results/saved-reaction-tag.md)

## Relationships

- Result family: [`SavedReactionTag`](https://edm115.github.io/miniproto/reference/telegram/types/results/saved-reaction-tag.md)
- Accepted by: [`messages.savedReactionTags`](https://edm115.github.io/miniproto/reference/telegram/types/messages/saved-reaction-tags.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
