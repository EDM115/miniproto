# phone.phoneCall

Source: https://edm115.github.io/miniproto/reference/telegram/types/phone/phone-call/

## Signature

```tl
phone.phoneCall#ec82e140 phone_call:PhoneCall users:Vector<User> = phone.PhoneCall;
```

## Result type

`phone.PhoneCall`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| phone_call | PhoneCall | — | — |  |
| users | Vector<User> | — | — |  |

## Python binding

```python
from miniproto.raw.types import PhonePhoneCall
```

Public access: `miniproto.raw.types.PhonePhoneCall`.

## Result family

[`phone.PhoneCall`](https://edm115.github.io/miniproto/reference/telegram/types/results/phone-phone-call.md)

## Relationships

- Result family: [`phone.PhoneCall`](https://edm115.github.io/miniproto/reference/telegram/types/results/phone-phone-call.md)
- Returned by: [`phone.acceptCall()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/accept-call.md), [`phone.confirmCall()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/confirm-call.md), [`phone.requestCall()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/request-call.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
