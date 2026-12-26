---
title: "invokeWithBusinessConnection"
description: "Telegram function invokeWithBusinessConnection() returning X."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "invokeWithBusinessConnection"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0xdd289f8e"
---

## Signature

```tl
invokeWithBusinessConnection#dd289f8e connection_id:string query:!X = X;
```

## Result type

`X`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| connection_id | string | — | — |  |
| query | !X | — | — |  |

## Python binding

```python
from miniproto.raw.functions import InvokeWithBusinessConnection
```

Public access: `miniproto.raw.functions.InvokeWithBusinessConnection`.

## Result family

`X` (no selected constructor result-family page)

## RPC errors

No RPC errors are mapped to this method by the pinned error database.

## Accepted types

`X` (no selected constructor result-family page)


## Returned types

`X` (no selected constructor result-family page)


## Related methods

[`initConnection()`](/reference/telegram/functions/base/init-connection/), [`invokeAfterMsg()`](/reference/telegram/functions/base/invoke-after-msg/), [`invokeAfterMsgs()`](/reference/telegram/functions/base/invoke-after-msgs/), [`invokeWithApnsSecret()`](/reference/telegram/functions/base/invoke-with-apns-secret/), [`invokeWithGooglePlayIntegrity()`](/reference/telegram/functions/base/invoke-with-google-play-integrity/), [`invokeWithLayer()`](/reference/telegram/functions/base/invoke-with-layer/), [`invokeWithMessagesRange()`](/reference/telegram/functions/base/invoke-with-messages-range/), [`invokeWithReCaptcha()`](/reference/telegram/functions/base/invoke-with-re-captcha/), [`invokeWithTakeout()`](/reference/telegram/functions/base/invoke-with-takeout/), [`invokeWithoutUpdates()`](/reference/telegram/functions/base/invoke-without-updates/)

[Schema sources](/reference/telegram/#provenance)
