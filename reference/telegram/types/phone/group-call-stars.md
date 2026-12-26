# phone.groupCallStars

Source: https://edm115.github.io/miniproto/reference/telegram/types/phone/group-call-stars/

## Signature

```tl
phone.groupCallStars#9d1dbd26 total_stars:long top_donors:Vector<GroupCallDonor> chats:Vector<Chat> users:Vector<User> = phone.GroupCallStars;
```

## Result type

`phone.GroupCallStars`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| total_stars | long | — | — |  |
| top_donors | Vector<GroupCallDonor> | — | — |  |
| chats | Vector<Chat> | — | — |  |
| users | Vector<User> | — | — |  |

## Python binding

```python
from miniproto.raw.types import PhoneGroupCallStars
```

Public access: `miniproto.raw.types.PhoneGroupCallStars`.

## Result family

[`phone.GroupCallStars`](https://edm115.github.io/miniproto/reference/telegram/types/results/phone-group-call-stars.md)

## Relationships

- Result family: [`phone.GroupCallStars`](https://edm115.github.io/miniproto/reference/telegram/types/results/phone-group-call-stars.md)
- Returned by: [`phone.getGroupCallStars()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/get-group-call-stars.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
