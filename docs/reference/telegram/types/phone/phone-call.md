---
title: "phone.phoneCall"
description: "Telegram type phone.phoneCall returning phone.PhoneCall."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "phone.phoneCall"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "phone"
layer: 238
schema_source: "tdlib"
constructor_id: "0xec82e140"
---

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

[`phone.PhoneCall`](/reference/telegram/types/results/phone-phone-call/)

## Relationships

- Result family: [`phone.PhoneCall`](/reference/telegram/types/results/phone-phone-call/)
- Returned by: [`phone.acceptCall()`](/reference/telegram/functions/phone/accept-call/), [`phone.confirmCall()`](/reference/telegram/functions/phone/confirm-call/), [`phone.requestCall()`](/reference/telegram/functions/phone/request-call/)

[Schema sources](/reference/telegram/#provenance)
