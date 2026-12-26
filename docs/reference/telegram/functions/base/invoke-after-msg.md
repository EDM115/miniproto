---
title: "invokeAfterMsg"
description: "Telegram function invokeAfterMsg() returning X."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "invokeAfterMsg"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0xcb9f372d"
---

## Signature

```tl
invokeAfterMsg#cb9f372d msg_id:long query:!X = X;
```

## Result type

`X`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| msg_id | long | — | — |  |
| query | !X | — | — |  |

## Python binding

```python
from miniproto.raw.functions import InvokeAfterMsg
```

Public access: `miniproto.raw.functions.InvokeAfterMsg`.

## Result family

`X` (no selected constructor result-family page)

## RPC errors

No RPC errors are mapped to this method by the pinned error database.

## Accepted types

`X` (no selected constructor result-family page)


## Returned types

`X` (no selected constructor result-family page)


## Related methods

[`initConnection()`](/reference/telegram/functions/base/init-connection/), [`invokeAfterMsgs()`](/reference/telegram/functions/base/invoke-after-msgs/), [`invokeWithApnsSecret()`](/reference/telegram/functions/base/invoke-with-apns-secret/), [`invokeWithBusinessConnection()`](/reference/telegram/functions/base/invoke-with-business-connection/), [`invokeWithGooglePlayIntegrity()`](/reference/telegram/functions/base/invoke-with-google-play-integrity/), [`invokeWithLayer()`](/reference/telegram/functions/base/invoke-with-layer/), [`invokeWithMessagesRange()`](/reference/telegram/functions/base/invoke-with-messages-range/), [`invokeWithReCaptcha()`](/reference/telegram/functions/base/invoke-with-re-captcha/), [`invokeWithTakeout()`](/reference/telegram/functions/base/invoke-with-takeout/), [`invokeWithoutUpdates()`](/reference/telegram/functions/base/invoke-without-updates/)

[Schema sources](/reference/telegram/#provenance)
