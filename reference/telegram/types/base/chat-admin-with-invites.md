# chatAdminWithInvites

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/chat-admin-with-invites/

## Signature

```tl
chatAdminWithInvites#f2ecef23 admin_id:long invites_count:int revoked_invites_count:int = ChatAdminWithInvites;
```

## Result type

`ChatAdminWithInvites`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| admin_id | long | — | — |  |
| invites_count | int | — | — |  |
| revoked_invites_count | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import ChatAdminWithInvites
```

Public access: `miniproto.raw.types.ChatAdminWithInvites`.

## Result family

[`ChatAdminWithInvites`](https://edm115.github.io/miniproto/reference/telegram/types/results/chat-admin-with-invites.md)

## Relationships

- Result family: [`ChatAdminWithInvites`](https://edm115.github.io/miniproto/reference/telegram/types/results/chat-admin-with-invites.md)
- Accepted by: [`messages.chatAdminsWithInvites`](https://edm115.github.io/miniproto/reference/telegram/types/messages/chat-admins-with-invites.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
