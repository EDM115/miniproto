# smsJob

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/sms-job/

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

[`SmsJob`](https://edm115.github.io/miniproto/reference/telegram/types/results/sms-job.md)

## Relationships

- Result family: [`SmsJob`](https://edm115.github.io/miniproto/reference/telegram/types/results/sms-job.md)
- Returned by: [`smsjobs.getSmsJob()`](https://edm115.github.io/miniproto/reference/telegram/functions/smsjobs/get-sms-job.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
