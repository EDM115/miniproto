# REACTIONS_TOO_MANY

Source: https://edm115.github.io/miniproto/reference/telegram/errors/reactions-too-many/

The message already has exactly `reactions_uniq_max` reaction emojis, you can't react with a new emoji, see [the docs for more info &raquo;](https://core.telegram.org/api/config#client-configuration).

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.sendReaction()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-reaction.md)

## Python error class

```python
from miniproto.errors import ReactionsTooMany
```

Public access: `miniproto.errors.ReactionsTooMany`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
