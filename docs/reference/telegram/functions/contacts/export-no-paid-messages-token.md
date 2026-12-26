---
title: "contacts.exportNoPaidMessagesToken"
description: "Telegram function contacts.exportNoPaidMessagesToken() returning ExportedNoPaidMessagesToken."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "contacts.exportNoPaidMessagesToken"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "contacts"
layer: 238
schema_source: "tdlib"
constructor_id: "0x83c586ae"
---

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

[`ExportedNoPaidMessagesToken`](/reference/telegram/types/results/exported-no-paid-messages-token/)

## RPC errors

No RPC errors are mapped to this method by the pinned error database.

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`ExportedNoPaidMessagesToken`](/reference/telegram/types/results/exported-no-paid-messages-token/)
Known selected constructors: [`exportedNoPaidMessagesToken`](/reference/telegram/types/base/exported-no-paid-messages-token/)

[Schema sources](/reference/telegram/#provenance)
