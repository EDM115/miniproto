# messages.translateResult

Source: https://edm115.github.io/miniproto/reference/telegram/types/messages/translate-result/

## Signature

```tl
messages.translateResult#33db32f8 result:Vector<TextWithEntities> = messages.TranslatedText;
```

## Result type

`messages.TranslatedText`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| result | Vector<TextWithEntities> | — | — |  |

## Python binding

```python
from miniproto.raw.types import MessagesTranslateResult
```

Public access: `miniproto.raw.types.MessagesTranslateResult`.

## Result family

[`messages.TranslatedText`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-translated-text.md)

## Relationships

- Result family: [`messages.TranslatedText`](https://edm115.github.io/miniproto/reference/telegram/types/results/messages-translated-text.md)
- Returned by: [`feed.translatePosts()`](https://edm115.github.io/miniproto/reference/telegram/functions/feed/translate-posts.md), [`messages.translateText()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/translate-text.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
