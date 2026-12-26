---
title: "smsJob"
description: "Telegram type smsJob returning SmsJob."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "smsJob"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0xe6a1eeb8"
---

## Signature

```tl
smsJob#e6a1eeb8 job_id:string phone_number:string text:string = SmsJob;
```

## Result type

`SmsJob`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| job_id | string | — | — |  |
| phone_number | string | — | — |  |
| text | string | — | — |  |

## Python binding

```python
from miniproto.raw.types import SmsJob
```

Public access: `miniproto.raw.types.SmsJob`.

## Result family

[`SmsJob`](/reference/telegram/types/results/sms-job/)

## Relationships

- Result family: [`SmsJob`](/reference/telegram/types/results/sms-job/)
- Returned by: [`smsjobs.getSmsJob()`](/reference/telegram/functions/smsjobs/get-sms-job/)

[Schema sources](/reference/telegram/#provenance)
