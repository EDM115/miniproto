---
title: "phoneCallDiscardReasonMigrateConferenceCall"
description: "Telegram type phoneCallDiscardReasonMigrateConferenceCall returning PhoneCallDiscardReason."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "phoneCallDiscardReasonMigrateConferenceCall"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x9fbbf1f7"
---

## Signature

```tl
phoneCallDiscardReasonMigrateConferenceCall#9fbbf1f7 slug:string = PhoneCallDiscardReason;
```

## Result type

`PhoneCallDiscardReason`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| slug | string | — | — |  |

## Python binding

```python
from miniproto.raw.types import PhoneCallDiscardReasonMigrateConferenceCall
```

Public access: `miniproto.raw.types.PhoneCallDiscardReasonMigrateConferenceCall`.

## Result family

[`PhoneCallDiscardReason`](/reference/telegram/types/results/phone-call-discard-reason/)

## Relationships

- Result family: [`PhoneCallDiscardReason`](/reference/telegram/types/results/phone-call-discard-reason/)
- Related constructors: [`phoneCallDiscardReasonBusy`](/reference/telegram/types/base/phone-call-discard-reason-busy/), [`phoneCallDiscardReasonDisconnect`](/reference/telegram/types/base/phone-call-discard-reason-disconnect/), [`phoneCallDiscardReasonHangup`](/reference/telegram/types/base/phone-call-discard-reason-hangup/), [`phoneCallDiscardReasonMissed`](/reference/telegram/types/base/phone-call-discard-reason-missed/)
- Accepted by: [`phone.discardCall()`](/reference/telegram/functions/phone/discard-call/), [`messageActionPhoneCall`](/reference/telegram/types/base/message-action-phone-call/), [`phoneCallDiscarded`](/reference/telegram/types/base/phone-call-discarded/)

[Schema sources](/reference/telegram/#provenance)
