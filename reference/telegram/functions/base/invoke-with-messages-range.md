# invokeWithMessagesRange()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/base/invoke-with-messages-range/

## Signature

```tl
invokeWithMessagesRange#365275f2 range:MessageRange query:!X = X;
```

## Result type

`X`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| range | MessageRange | — | — |  |
| query | !X | — | — |  |

## Python binding

```python
from miniproto.raw.functions import InvokeWithMessagesRange
```

Public access: `miniproto.raw.functions.InvokeWithMessagesRange`.

## Result family

`X` (no selected constructor result-family page)

## RPC errors

No RPC errors are mapped to this method by the pinned error database.

## Accepted types

[`MessageRange`](https://edm115.github.io/miniproto/reference/telegram/types/results/message-range.md), `X` (no selected constructor result-family page)
Known selected constructors: [`messageRange`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-range.md)

## Returned types

`X` (no selected constructor result-family page)


## Related methods

[`initConnection()`](https://edm115.github.io/miniproto/reference/telegram/functions/base/init-connection.md), [`invokeAfterMsg()`](https://edm115.github.io/miniproto/reference/telegram/functions/base/invoke-after-msg.md), [`invokeAfterMsgs()`](https://edm115.github.io/miniproto/reference/telegram/functions/base/invoke-after-msgs.md), [`invokeWithApnsSecret()`](https://edm115.github.io/miniproto/reference/telegram/functions/base/invoke-with-apns-secret.md), [`invokeWithBusinessConnection()`](https://edm115.github.io/miniproto/reference/telegram/functions/base/invoke-with-business-connection.md), [`invokeWithGooglePlayIntegrity()`](https://edm115.github.io/miniproto/reference/telegram/functions/base/invoke-with-google-play-integrity.md), [`invokeWithLayer()`](https://edm115.github.io/miniproto/reference/telegram/functions/base/invoke-with-layer.md), [`invokeWithReCaptcha()`](https://edm115.github.io/miniproto/reference/telegram/functions/base/invoke-with-re-captcha.md), [`invokeWithTakeout()`](https://edm115.github.io/miniproto/reference/telegram/functions/base/invoke-with-takeout.md), [`invokeWithoutUpdates()`](https://edm115.github.io/miniproto/reference/telegram/functions/base/invoke-without-updates.md), [`messages.getSplitRanges()`](https://edm115.github.io/miniproto/reference/telegram/functions/messages/get-split-ranges.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
