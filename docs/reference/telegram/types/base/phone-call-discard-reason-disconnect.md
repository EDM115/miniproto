---
title: "phoneCallDiscardReasonDisconnect"
description: "Telegram type phoneCallDiscardReasonDisconnect returning PhoneCallDiscardReason."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "phoneCallDiscardReasonDisconnect"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0xe095c1a0"
---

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

[`PhoneCallDiscardReason`](/reference/telegram/types/results/phone-call-discard-reason/)

## Relationships

- Result family: [`PhoneCallDiscardReason`](/reference/telegram/types/results/phone-call-discard-reason/)
- Related constructors: [`phoneCallDiscardReasonBusy`](/reference/telegram/types/base/phone-call-discard-reason-busy/), [`phoneCallDiscardReasonHangup`](/reference/telegram/types/base/phone-call-discard-reason-hangup/), [`phoneCallDiscardReasonMigrateConferenceCall`](/reference/telegram/types/base/phone-call-discard-reason-migrate-conference-call/), [`phoneCallDiscardReasonMissed`](/reference/telegram/types/base/phone-call-discard-reason-missed/)
- Accepted by: [`phone.discardCall()`](/reference/telegram/functions/phone/discard-call/), [`messageActionPhoneCall`](/reference/telegram/types/base/message-action-phone-call/), [`phoneCallDiscarded`](/reference/telegram/types/base/phone-call-discarded/)

[Schema sources](/reference/telegram/#provenance)
