# phone.joinAsPeers

Source: https://edm115.github.io/miniproto/reference/telegram/types/phone/join-as-peers/

## Signature

```tl
phone.joinAsPeers#afe5623f peers:Vector<Peer> chats:Vector<Chat> users:Vector<User> = phone.JoinAsPeers;
```

## Result type

`phone.JoinAsPeers`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| peers | Vector<Peer> | — | — |  |
| chats | Vector<Chat> | — | — |  |
| users | Vector<User> | — | — |  |

## Python binding

```python
from miniproto.raw.types import PhoneJoinAsPeers
```

Public access: `miniproto.raw.types.PhoneJoinAsPeers`.

## Result family

[`phone.JoinAsPeers`](https://edm115.github.io/miniproto/reference/telegram/types/results/phone-join-as-peers.md)

## Relationships

- Result family: [`phone.JoinAsPeers`](https://edm115.github.io/miniproto/reference/telegram/types/results/phone-join-as-peers.md)
- Returned by: [`phone.getGroupCallJoinAs()`](https://edm115.github.io/miniproto/reference/telegram/functions/phone/get-group-call-join-as.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
