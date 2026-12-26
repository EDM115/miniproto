# messages.savedReactionTags

Source: https://edm115.github.io/miniproto/reference/telegram/types/messages/saved-reaction-tags/

## Signature

```tl
messages.savedReactionTags#3259950a tags:Vector<SavedReactionTag> hash:long = messages.SavedReactionTags;
```

## Result type

`messages.SavedReactionTags`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| tags | Vector<SavedReactionTag> | — | — |  |
| hash | long | — | — |  |

## Python binding

```python
from miniproto.raw.types import MessagesSavedReactionTags
```

Public access: `miniproto.raw.types.MessagesSavedReactionTags`.

## Result family

[`messages.SavedReactionTags`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-saved-reaction-tags.md)

## Relationships

- Result family: [`messages.SavedReactionTags`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-saved-reaction-tags.md)
- Related constructors: [`messages.savedReactionTagsNotModified`](https://edm115.github.io/miniproto/reference/telegram/types/messages/saved-reaction-tags-not-modified.md)
- Returned by: [`messages.getSavedReactionTags()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-saved-reaction-tags.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
