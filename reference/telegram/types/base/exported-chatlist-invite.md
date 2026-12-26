# exportedChatlistInvite

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/exported-chatlist-invite/

## Signature

```tl
exportedChatlistInvite#0c5181ac flags:# title:string url:string peers:Vector<Peer> = ExportedChatlistInvite;
```

## Result type

`ExportedChatlistInvite`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| title | string | — | — |  |
| url | string | — | — |  |
| peers | Vector<Peer> | — | — |  |

## Python binding

```python
from miniproto.raw.types import ExportedChatlistInvite
```

Public access: `miniproto.raw.types.ExportedChatlistInvite`.

## Result family

[`ExportedChatlistInvite`](https://edm115.github.io/miniproto/reference/telegram/types/results/exported-chatlist-invite.md)

## Relationships

- Result family: [`ExportedChatlistInvite`](https://edm115.github.io/miniproto/reference/telegram/types/results/exported-chatlist-invite.md)
- Accepted by: [`chatlists.exportedChatlistInvite`](https://edm115.github.io/miniproto/reference/telegram/types/chatlists/exported-chatlist-invite.md), [`chatlists.exportedInvites`](https://edm115.github.io/miniproto/reference/telegram/types/chatlists/exported-invites.md)
- Returned by: [`chatlists.editExportedInvite()`](https://edm115.github.io/miniproto/reference/telegram/functions/chatlists/edit-exported-invite.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
