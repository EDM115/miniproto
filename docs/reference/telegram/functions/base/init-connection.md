---
title: "initConnection"
description: "Telegram function initConnection() returning X."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "initConnection"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0xc1cd5ea9"
---

## Signature

```tl
initConnection#c1cd5ea9 flags:# api_id:int device_model:string system_version:string app_version:string system_lang_code:string lang_pack:string lang_code:string proxy:flags.0?InputClientProxy params:flags.1?JSONValue query:!X = X;
```

## Result type

`X`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| api_id | int | — | — |  |
| device_model | string | — | — |  |
| system_version | string | — | — |  |
| app_version | string | — | — |  |
| system_lang_code | string | — | — |  |
| lang_pack | string | — | — |  |
| lang_code | string | — | — |  |
| proxy | flags.0?InputClientProxy | flags.0 | — |  |
| params | flags.1?JSONValue | flags.1 | — |  |
| query | !X | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| proxy | 0 | Controlled by `flags`; present when this bit is set. |
| params | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.functions import InitConnection
```

Public access: `miniproto.raw.functions.InitConnection`.

## Result family

`X` (no selected constructor result-family page)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`CONNECTION_LAYER_INVALID`](/reference/telegram/errors/connection-layer-invalid/) | Layer invalid. |

## Accepted types

[`InputClientProxy`](/reference/telegram/types/results/input-client-proxy/), [`JSONValue`](/reference/telegram/types/results/jsonvalue/), `X` (no selected constructor result-family page)
Known selected constructors: [`inputClientProxy`](/reference/telegram/types/base/input-client-proxy/), [`jsonArray`](/reference/telegram/types/base/json-array/), [`jsonBool`](/reference/telegram/types/base/json-bool/), [`jsonNull`](/reference/telegram/types/base/json-null/), [`jsonNumber`](/reference/telegram/types/base/json-number/), [`jsonObject`](/reference/telegram/types/base/json-object/), [`jsonString`](/reference/telegram/types/base/json-string/)

## Returned types

`X` (no selected constructor result-family page)


## Related methods

[`invokeAfterMsg()`](/reference/telegram/functions/base/invoke-after-msg/), [`invokeAfterMsgs()`](/reference/telegram/functions/base/invoke-after-msgs/), [`invokeWithApnsSecret()`](/reference/telegram/functions/base/invoke-with-apns-secret/), [`invokeWithBusinessConnection()`](/reference/telegram/functions/base/invoke-with-business-connection/), [`invokeWithGooglePlayIntegrity()`](/reference/telegram/functions/base/invoke-with-google-play-integrity/), [`invokeWithLayer()`](/reference/telegram/functions/base/invoke-with-layer/), [`invokeWithMessagesRange()`](/reference/telegram/functions/base/invoke-with-messages-range/), [`invokeWithReCaptcha()`](/reference/telegram/functions/base/invoke-with-re-captcha/), [`invokeWithTakeout()`](/reference/telegram/functions/base/invoke-with-takeout/), [`invokeWithoutUpdates()`](/reference/telegram/functions/base/invoke-without-updates/)

## Availability evidence

- unauthenticated allowed

[Schema sources](/reference/telegram/#provenance)
