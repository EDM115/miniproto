---
title: "invokeWithMessagesRange"
description: "Telegram function invokeWithMessagesRange() returning X."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "invokeWithMessagesRange"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x365275f2"
---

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

[`MessageRange`](/reference/telegram/types/results/message-range/), `X` (no selected constructor result-family page)
Known selected constructors: [`messageRange`](/reference/telegram/types/base/message-range/)

## Returned types

`X` (no selected constructor result-family page)


## Related methods

[`initConnection()`](/reference/telegram/functions/base/init-connection/), [`invokeAfterMsg()`](/reference/telegram/functions/base/invoke-after-msg/), [`invokeAfterMsgs()`](/reference/telegram/functions/base/invoke-after-msgs/), [`invokeWithApnsSecret()`](/reference/telegram/functions/base/invoke-with-apns-secret/), [`invokeWithBusinessConnection()`](/reference/telegram/functions/base/invoke-with-business-connection/), [`invokeWithGooglePlayIntegrity()`](/reference/telegram/functions/base/invoke-with-google-play-integrity/), [`invokeWithLayer()`](/reference/telegram/functions/base/invoke-with-layer/), [`invokeWithReCaptcha()`](/reference/telegram/functions/base/invoke-with-re-captcha/), [`invokeWithTakeout()`](/reference/telegram/functions/base/invoke-with-takeout/), [`invokeWithoutUpdates()`](/reference/telegram/functions/base/invoke-without-updates/), [`messages.getSplitRanges()`](/reference/telegram/functions/messages/get-split-ranges/)

[Schema sources](/reference/telegram/#provenance)
