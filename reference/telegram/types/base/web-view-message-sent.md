# webViewMessageSent

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/web-view-message-sent/

## Signature

```tl
webViewMessageSent#0c94511c flags:# msg_id:flags.0?InputBotInlineMessageID = WebViewMessageSent;
```

## Result type

`WebViewMessageSent`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| msg_id | flags.0?InputBotInlineMessageID | flags.0 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| msg_id | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import WebViewMessageSent
```

Public access: `miniproto.raw.types.WebViewMessageSent`.

## Result family

[`WebViewMessageSent`](https://edm115.github.io/miniproto/reference/telegram/types/results/web-view-message-sent.md)

## Relationships

- Result family: [`WebViewMessageSent`](https://edm115.github.io/miniproto/reference/telegram/types/results/web-view-message-sent.md)
- Returned by: [`messages.sendWebViewResultMessage()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/send-web-view-result-message.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
