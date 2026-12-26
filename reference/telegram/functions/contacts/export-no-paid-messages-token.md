# contacts.exportNoPaidMessagesToken()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/contacts/export-no-paid-messages-token/

## Signature

```tl
contacts.exportNoPaidMessagesToken#83c586ae flags:# revoke:flags.0?true temporary:flags.1?true = ExportedNoPaidMessagesToken;
```

## Result type

`ExportedNoPaidMessagesToken`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| revoke | flags.0?true | flags.0 | — |  |
| temporary | flags.1?true | flags.1 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| revoke | 0 | Controlled by `flags`; present when this bit is set. |
| temporary | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.functions import ContactsExportNoPaidMessagesToken
```

Public access: `miniproto.raw.functions.ContactsExportNoPaidMessagesToken`.

## Result family

[`ExportedNoPaidMessagesToken`](https://edm115.github.io/miniproto/reference/telegram/types/results/exported-no-paid-messages-token.md)

## RPC errors

No RPC errors are mapped to this method by the pinned error database.

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`ExportedNoPaidMessagesToken`](https://edm115.github.io/miniproto/reference/telegram/types/results/exported-no-paid-messages-token.md)
Known selected constructors: [`exportedNoPaidMessagesToken`](https://edm115.github.io/miniproto/reference/telegram/types/base/exported-no-paid-messages-token.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
