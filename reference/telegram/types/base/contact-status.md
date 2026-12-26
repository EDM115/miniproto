# contactStatus

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/contact-status/

## Signature

```tl
contactStatus#16d9703b user_id:long status:UserStatus = ContactStatus;
```

## Result type

`ContactStatus`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| user_id | long | — | — |  |
| status | UserStatus | — | — |  |

## Python binding

```python
from miniproto.raw.types import ContactStatus
```

Public access: `miniproto.raw.types.ContactStatus`.

## Result family

[`ContactStatus`](https://edm115.github.io/miniproto/reference/telegram/types/results/contact-status.md)

## Relationships

- Result family: [`ContactStatus`](https://edm115.github.io/miniproto/reference/telegram/types/results/contact-status.md)
- Returned by: [`contacts.getStatuses()`](https://edm115.github.io/miniproto/reference/telegram/functions/contacts/get-statuses.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
