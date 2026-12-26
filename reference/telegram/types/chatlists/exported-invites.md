# chatlists.exportedInvites

Source: https://edm115.github.io/miniproto/reference/telegram/types/chatlists/exported-invites/

## Signature

```tl
chatlists.exportedInvites#10ab6dc7 invites:Vector<ExportedChatlistInvite> chats:Vector<Chat> users:Vector<User> = chatlists.ExportedInvites;
```

## Result type

`chatlists.ExportedInvites`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| invites | Vector<ExportedChatlistInvite> | — | — |  |
| chats | Vector<Chat> | — | — |  |
| users | Vector<User> | — | — |  |

## Python binding

```python
from miniproto.raw.types import ChatlistsExportedInvites
```

Public access: `miniproto.raw.types.ChatlistsExportedInvites`.

## Result family

[`chatlists.ExportedInvites`](https://edm115.github.io/miniproto/reference/telegram/types/results/chatlists-exported-invites.md)

## Relationships

- Result family: [`chatlists.ExportedInvites`](https://edm115.github.io/miniproto/reference/telegram/types/results/chatlists-exported-invites.md)
- Returned by: [`chatlists.getExportedInvites()`](https://edm115.github.io/miniproto/reference/telegram/functions/chatlists/get-exported-invites.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
