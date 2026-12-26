# inputPhoneCall

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/input-phone-call/

## Signature

```tl
inputPhoneCall#1e36fded id:long access_hash:long = InputPhoneCall;
```

## Result type

`InputPhoneCall`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| id | long | — | — |  |
| access_hash | long | — | — |  |

## Python binding

```python
from miniproto.raw.types import InputPhoneCall
```

Public access: `miniproto.raw.types.InputPhoneCall`.

## Result family

[`InputPhoneCall`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-phone-call.md)

## Relationships

- Result family: [`InputPhoneCall`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-phone-call.md)
- Accepted by: [`phone.acceptCall()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/accept-call.md), [`phone.confirmCall()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/confirm-call.md), [`phone.discardCall()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/discard-call.md), [`phone.receivedCall()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/received-call.md), [`phone.saveCallDebug()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/save-call-debug.md), [`phone.saveCallLog()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/save-call-log.md), [`phone.sendSignalingData()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/send-signaling-data.md), [`phone.setCallRating()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/set-call-rating.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
