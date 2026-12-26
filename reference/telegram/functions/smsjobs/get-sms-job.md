# smsjobs.getSmsJob()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/smsjobs/get-sms-job/

## Signature

```tl
smsjobs.getSmsJob#778d902f job_id:string = SmsJob;
```

## Result type

`SmsJob`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| job_id | string | — | — |  |

## Python binding

```python
from miniproto.raw.functions import SmsjobsGetSmsJob
```

Public access: `miniproto.raw.functions.SmsjobsGetSmsJob`.

## Result family

[`SmsJob`](https://edm115.github.io/miniproto/reference/telegram/types/results/sms-job.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`SMSJOB_ID_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/smsjob-id-invalid.md) | The specified job ID is invalid. |
| 401 | [`AUTH_KEY_UNREGISTERED`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-key-unregistered.md) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`SmsJob`](https://edm115.github.io/miniproto/reference/telegram/types/results/sms-job.md)
Known selected constructors: [`smsJob`](https://edm115.github.io/miniproto/reference/telegram/types/base/sms-job.md)

## Availability evidence

- user only

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
