---
title: "invokeWithLayer"
description: "Telegram function invokeWithLayer() returning X."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "invokeWithLayer"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0xda9b0d0d"
---

## Signature

```tl
invokeWithLayer#da9b0d0d layer:int query:!X = X;
```

## Result type

`X`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| layer | int | — | — |  |
| query | !X | — | — |  |

## Python binding

```python
from miniproto.raw.functions import InvokeWithLayer
```

Public access: `miniproto.raw.functions.InvokeWithLayer`.

## Result family

`X` (no selected constructor result-family page)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`AUTH_BYTES_INVALID`](/reference/telegram/errors/auth-bytes-invalid/) | The provided authorization is invalid. |
| 400 | [`CDN_METHOD_INVALID`](/reference/telegram/errors/cdn-method-invalid/) | You can't call this method in a CDN DC. |
| 400 | [`CONNECTION_API_ID_INVALID`](/reference/telegram/errors/connection-api-id-invalid/) | The provided API id is invalid. |
| 400 | [`CONNECTION_LAYER_INVALID`](/reference/telegram/errors/connection-layer-invalid/) | Layer invalid. |
| 400 | [`INVITE_HASH_EXPIRED`](/reference/telegram/errors/invite-hash-expired/) | The invite link has expired. |
| 403 | [`CHAT_WRITE_FORBIDDEN`](/reference/telegram/errors/chat-write-forbidden-403/) | You can't write in this chat. |
| 406 | [`INVITE_HASH_EXPIRED`](/reference/telegram/errors/invite-hash-expired-406/) | The invite link has expired. |

## Accepted types

`X` (no selected constructor result-family page)


## Returned types

`X` (no selected constructor result-family page)


## Related methods

[`initConnection()`](/reference/telegram/functions/base/init-connection/), [`invokeAfterMsg()`](/reference/telegram/functions/base/invoke-after-msg/), [`invokeAfterMsgs()`](/reference/telegram/functions/base/invoke-after-msgs/), [`invokeWithApnsSecret()`](/reference/telegram/functions/base/invoke-with-apns-secret/), [`invokeWithBusinessConnection()`](/reference/telegram/functions/base/invoke-with-business-connection/), [`invokeWithGooglePlayIntegrity()`](/reference/telegram/functions/base/invoke-with-google-play-integrity/), [`invokeWithMessagesRange()`](/reference/telegram/functions/base/invoke-with-messages-range/), [`invokeWithReCaptcha()`](/reference/telegram/functions/base/invoke-with-re-captcha/), [`invokeWithTakeout()`](/reference/telegram/functions/base/invoke-with-takeout/), [`invokeWithoutUpdates()`](/reference/telegram/functions/base/invoke-without-updates/)

## Availability evidence

- unauthenticated allowed

[Schema sources](/reference/telegram/#provenance)
