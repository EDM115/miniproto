---
title: "inputPhoneCall"
description: "Telegram type inputPhoneCall returning InputPhoneCall."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "inputPhoneCall"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x1e36fded"
---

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

[`InputPhoneCall`](/reference/telegram/types/results/input-phone-call/)

## Relationships

- Result family: [`InputPhoneCall`](/reference/telegram/types/results/input-phone-call/)
- Accepted by: [`phone.acceptCall()`](/reference/telegram/functions/phone/accept-call/), [`phone.confirmCall()`](/reference/telegram/functions/phone/confirm-call/), [`phone.discardCall()`](/reference/telegram/functions/phone/discard-call/), [`phone.receivedCall()`](/reference/telegram/functions/phone/received-call/), [`phone.saveCallDebug()`](/reference/telegram/functions/phone/save-call-debug/), [`phone.saveCallLog()`](/reference/telegram/functions/phone/save-call-log/), [`phone.sendSignalingData()`](/reference/telegram/functions/phone/send-signaling-data/), [`phone.setCallRating()`](/reference/telegram/functions/phone/set-call-rating/)

[Schema sources](/reference/telegram/#provenance)
