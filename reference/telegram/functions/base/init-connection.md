# initConnection()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/base/init-connection/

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
| 400 | [`CONNECTION_LAYER_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/connection-layer-invalid.md) | Layer invalid. |

## Accepted types

[`InputClientProxy`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-client-proxy.md), [`JSONValue`](https://edm115.github.io/miniproto/reference/telegram/types/results/jsonvalue.md), `X` (no selected constructor result-family page)
Known selected constructors: [`inputClientProxy`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-client-proxy.md), [`jsonArray`](https://edm115.github.io/miniproto/reference/telegram/types/base/json-array.md), [`jsonBool`](https://edm115.github.io/miniproto/reference/telegram/types/base/json-bool.md), [`jsonNull`](https://edm115.github.io/miniproto/reference/telegram/types/base/json-null.md), [`jsonNumber`](https://edm115.github.io/miniproto/reference/telegram/types/base/json-number.md), [`jsonObject`](https://edm115.github.io/miniproto/reference/telegram/types/base/json-object.md), [`jsonString`](https://edm115.github.io/miniproto/reference/telegram/types/base/json-string.md)

## Returned types

`X` (no selected constructor result-family page)


## Related methods

[`invokeAfterMsg()`](https://edm115.github.io/miniproto/reference/telegram/functions/base/invoke-after-msg.md), [`invokeAfterMsgs()`](https://edm115.github.io/miniproto/reference/telegram/functions/base/invoke-after-msgs.md), [`invokeWithApnsSecret()`](https://edm115.github.io/miniproto/reference/telegram/functions/base/invoke-with-apns-secret.md), [`invokeWithBusinessConnection()`](https://edm115.github.io/miniproto/reference/telegram/functions/base/invoke-with-business-connection.md), [`invokeWithGooglePlayIntegrity()`](https://edm115.github.io/miniproto/reference/telegram/functions/base/invoke-with-google-play-integrity.md), [`invokeWithLayer()`](https://edm115.github.io/miniproto/reference/telegram/functions/base/invoke-with-layer.md), [`invokeWithMessagesRange()`](https://edm115.github.io/miniproto/reference/telegram/functions/base/invoke-with-messages-range.md), [`invokeWithReCaptcha()`](https://edm115.github.io/miniproto/reference/telegram/functions/base/invoke-with-re-captcha.md), [`invokeWithTakeout()`](https://edm115.github.io/miniproto/reference/telegram/functions/base/invoke-with-takeout.md), [`invokeWithoutUpdates()`](https://edm115.github.io/miniproto/reference/telegram/functions/base/invoke-without-updates.md)

## Availability evidence

- unauthenticated allowed

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
