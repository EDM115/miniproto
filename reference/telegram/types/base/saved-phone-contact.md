# savedPhoneContact

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/saved-phone-contact/

## Signature

```tl
savedPhoneContact#1142bd56 phone:string first_name:string last_name:string date:int = SavedContact;
```

## Result type

`SavedContact`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| phone | string | — | — |  |
| first_name | string | — | — |  |
| last_name | string | — | — |  |
| date | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import SavedPhoneContact
```

Public access: `miniproto.raw.types.SavedPhoneContact`.

## Result family

[`SavedContact`](https://edm115.github.io/miniproto/reference/telegram/types/results/saved-contact.md)

## Relationships

- Result family: [`SavedContact`](https://edm115.github.io/miniproto/reference/telegram/types/results/saved-contact.md)
- Returned by: [`contacts.getSaved()`](https://edm115.github.io/miniproto/reference/telegram/functions/contacts/get-saved.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
