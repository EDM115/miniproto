# inputPhoneContact

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/input-phone-contact/

## Signature

```tl
inputPhoneContact#6a1dc4be flags:# client_id:long phone:string first_name:string last_name:string note:flags.0?TextWithEntities = InputContact;
```

## Result type

`InputContact`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| client_id | long | — | — |  |
| phone | string | — | — |  |
| first_name | string | — | — |  |
| last_name | string | — | — |  |
| note | flags.0?TextWithEntities | flags.0 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| note | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import InputPhoneContact
```

Public access: `miniproto.raw.types.InputPhoneContact`.

## Result family

[`InputContact`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-contact.md)

## Relationships

- Result family: [`InputContact`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-contact.md)
- Accepted by: [`contacts.importContacts()`](https://edm115.github.io/miniproto/reference/telegram/functions/contacts/import-contacts.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
