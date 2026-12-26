# emojiKeywordsDifference

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/emoji-keywords-difference/

## Signature

```tl
emojiKeywordsDifference#5cc761bd lang_code:string from_version:int version:int keywords:Vector<EmojiKeyword> = EmojiKeywordsDifference;
```

## Result type

`EmojiKeywordsDifference`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| lang_code | string | — | — |  |
| from_version | int | — | — |  |
| version | int | — | — |  |
| keywords | Vector<EmojiKeyword> | — | — |  |

## Python binding

```python
from miniproto.raw.types import EmojiKeywordsDifference
```

Public access: `miniproto.raw.types.EmojiKeywordsDifference`.

## Result family

[`EmojiKeywordsDifference`](https://edm115.github.io/miniproto/reference/telegram/types/results/emoji-keywords-difference.md)

## Relationships

- Result family: [`EmojiKeywordsDifference`](https://edm115.github.io/miniproto/reference/telegram/types/results/emoji-keywords-difference.md)
- Returned by: [`messages.getEmojiKeywords()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-emoji-keywords.md), [`messages.getEmojiKeywordsDifference()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-emoji-keywords-difference.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
