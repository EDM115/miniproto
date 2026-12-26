# BOOSTS_REQUIRED

Source: https://edm115.github.io/miniproto/reference/telegram/errors/boosts-required/

The specified channel must first be [boosted by its users](https://core.telegram.org/api/boost) in order to perform this action.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`channels.updateColor()`](https://edm115.github.io/miniproto/reference/telegram/functions/channels/update-color.md), [`stories.canSendStory()`](https://edm115.github.io/miniproto/reference/telegram/functions/stories/can-send-story.md), [`stories.sendStory()`](https://edm115.github.io/miniproto/reference/telegram/functions/stories/send-story.md)

## Python error class

```python
from miniproto.errors import BoostsRequired
```

Public access: `miniproto.errors.BoostsRequired`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
