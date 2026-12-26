# BUSINESS_ADDRESS_ACTIVE

Source: https://edm115.github.io/miniproto/reference/telegram/errors/business-address-active/

The user is currently advertising a [Business Location](https://core.telegram.org/api/business#location), the location may only be changed (or removed) using [account.updateBusinessLocation &raquo;](https://core.telegram.org/method/account.updateBusinessLocation).  .

## Error details

- code: 406
- parameterized: no
- mapped methods: [`contacts.getLocated()`](https://edm115.github.io/miniproto/reference/telegram/functions/contacts/get-located.md)

## Python error class

```python
from miniproto.errors import BusinessAddressActive
```

Public access: `miniproto.errors.BusinessAddressActive`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
