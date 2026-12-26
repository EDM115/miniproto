# phoneCallDiscardReasonDisconnect

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/phone-call-discard-reason-disconnect/

## Signature

```tl
phoneCallDiscardReasonDisconnect#e095c1a0 = PhoneCallDiscardReason;
```

## Result type

`PhoneCallDiscardReason`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| — | — | — | — | This declaration has no parameters. |

## Python binding

```python
from miniproto.raw.types import PhoneCallDiscardReasonDisconnect
```

Public access: `miniproto.raw.types.PhoneCallDiscardReasonDisconnect`.

## Result family

[`PhoneCallDiscardReason`](https://edm115.github.io/miniproto/reference/telegram/types/results/phone-call-discard-reason.md)

## Relationships

- Result family: [`PhoneCallDiscardReason`](https://edm115.github.io/miniproto/reference/telegram/types/results/phone-call-discard-reason.md)
- Related constructors: [`phoneCallDiscardReasonBusy`](https://edm115.github.io/miniproto/reference/telegram/types/base/phone-call-discard-reason-busy.md), [`phoneCallDiscardReasonHangup`](https://edm115.github.io/miniproto/reference/telegram/types/base/phone-call-discard-reason-hangup.md), [`phoneCallDiscardReasonMigrateConferenceCall`](https://edm115.github.io/miniproto/reference/telegram/types/base/phone-call-discard-reason-migrate-conference-call.md), [`phoneCallDiscardReasonMissed`](https://edm115.github.io/miniproto/reference/telegram/types/base/phone-call-discard-reason-missed.md)
- Accepted by: [`phone.discardCall()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/discard-call.md), [`messageActionPhoneCall`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-action-phone-call.md), [`phoneCallDiscarded`](https://edm115.github.io/miniproto/reference/telegram/types/base/phone-call-discarded.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
