# phone.confirmCall()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/phone/confirm-call/

## Signature

```tl
phone.confirmCall#2efe1722 peer:InputPhoneCall g_a:bytes key_fingerprint:long protocol:PhoneCallProtocol = phone.PhoneCall;
```

## Result type

`phone.PhoneCall`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| peer | InputPhoneCall | — | — |  |
| g_a | bytes | — | — |  |
| key_fingerprint | long | — | — |  |
| protocol | PhoneCallProtocol | — | — |  |

## Python binding

```python
from miniproto.raw.functions import PhoneConfirmCall
```

Public access: `miniproto.raw.functions.PhoneConfirmCall`.

## Result family

[`phone.PhoneCall`](https://edm115.github.io/miniproto/reference/telegram/types/results/phone-phone-call.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`CALL_ALREADY_DECLINED`](https://edm115.github.io/miniproto/reference/telegram/errors/call-already-declined.md) | The call was already declined. |
| 400 | [`CALL_PEER_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/call-peer-invalid.md) | The provided call peer object is invalid. |
| 401 | [`AUTH_KEY_UNREGISTERED`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-key-unregistered.md) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

[`InputPhoneCall`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-phone-call.md), [`PhoneCallProtocol`](https://edm115.github.io/miniproto/reference/telegram/types/results/phone-call-protocol.md)
Known selected constructors: [`inputPhoneCall`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-phone-call.md), [`phoneCallProtocol`](https://edm115.github.io/miniproto/reference/telegram/types/base/phone-call-protocol.md)

## Returned types

[`phone.PhoneCall`](https://edm115.github.io/miniproto/reference/telegram/types/results/phone-phone-call.md)
Known selected constructors: [`phone.phoneCall`](https://edm115.github.io/miniproto/reference/telegram/types/phone/phone-call.md)

## Related methods

[`phone.acceptCall()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/accept-call.md), [`phone.discardCall()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/discard-call.md), [`phone.receivedCall()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/received-call.md), [`phone.requestCall()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/request-call.md), [`phone.saveCallDebug()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/save-call-debug.md), [`phone.saveCallLog()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/save-call-log.md), [`phone.sendSignalingData()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/send-signaling-data.md), [`phone.setCallRating()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/set-call-rating.md)

## Availability evidence

- user only

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
