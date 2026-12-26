# BUTTON_POS_INVALID

Source: https://edm115.github.io/miniproto/reference/telegram/errors/button-pos-invalid/

The position of one of the keyboard buttons is invalid (i.e. a Game or Pay button not in the first position, and so on...).

## Error details

- code: 400
- parameterized: no
- mapped methods: [`messages.sendMedia()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-media.md)

## Python error class

```python
from miniproto.errors import ButtonPosInvalid
```

Public access: `miniproto.errors.ButtonPosInvalid`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
