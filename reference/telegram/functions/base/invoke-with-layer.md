# invokeWithLayer()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/base/invoke-with-layer/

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
| 400 | [`AUTH_BYTES_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-bytes-invalid.md) | The provided authorization is invalid. |
| 400 | [`CDN_METHOD_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/cdn-method-invalid.md) | You can't call this method in a CDN DC. |
| 400 | [`CONNECTION_API_ID_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/connection-api-id-invalid.md) | The provided API id is invalid. |
| 400 | [`CONNECTION_LAYER_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/connection-layer-invalid.md) | Layer invalid. |
| 400 | [`INVITE_HASH_EXPIRED`](https://edm115.github.io/miniproto/reference/telegram/errors/invite-hash-expired.md) | The invite link has expired. |
| 403 | [`CHAT_WRITE_FORBIDDEN`](https://edm115.github.io/miniproto/reference/telegram/errors/chat-write-forbidden-403.md) | You can't write in this chat. |
| 406 | [`INVITE_HASH_EXPIRED`](https://edm115.github.io/miniproto/reference/telegram/errors/invite-hash-expired-406.md) | The invite link has expired. |

## Accepted types

`X` (no selected constructor result-family page)


## Returned types

`X` (no selected constructor result-family page)


## Related methods

[`initConnection()`](https://edm115.github.io/miniproto/reference/telegram/functions/base/init-connection.md), [`invokeAfterMsg()`](https://edm115.github.io/miniproto/reference/telegram/functions/base/invoke-after-msg.md), [`invokeAfterMsgs()`](https://edm115.github.io/miniproto/reference/telegram/functions/base/invoke-after-msgs.md), [`invokeWithApnsSecret()`](https://edm115.github.io/miniproto/reference/telegram/functions/base/invoke-with-apns-secret.md), [`invokeWithBusinessConnection()`](https://edm115.github.io/miniproto/reference/telegram/functions/base/invoke-with-business-connection.md), [`invokeWithGooglePlayIntegrity()`](https://edm115.github.io/miniproto/reference/telegram/functions/base/invoke-with-google-play-integrity.md), [`invokeWithMessagesRange()`](https://edm115.github.io/miniproto/reference/telegram/functions/base/invoke-with-messages-range.md), [`invokeWithReCaptcha()`](https://edm115.github.io/miniproto/reference/telegram/functions/base/invoke-with-re-captcha.md), [`invokeWithTakeout()`](https://edm115.github.io/miniproto/reference/telegram/functions/base/invoke-with-takeout.md), [`invokeWithoutUpdates()`](https://edm115.github.io/miniproto/reference/telegram/functions/base/invoke-without-updates.md)

## Availability evidence

- unauthenticated allowed

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
