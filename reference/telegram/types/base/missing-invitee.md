# missingInvitee

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/missing-invitee/

## Signature

```tl
missingInvitee#628c9224 flags:# premium_would_allow_invite:flags.0?true premium_required_for_pm:flags.1?true user_id:long = MissingInvitee;
```

## Result type

`MissingInvitee`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| premium_would_allow_invite | flags.0?true | flags.0 | — |  |
| premium_required_for_pm | flags.1?true | flags.1 | — |  |
| user_id | long | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| premium_would_allow_invite | 0 | Controlled by `flags`; present when this bit is set. |
| premium_required_for_pm | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import MissingInvitee
```

Public access: `miniproto.raw.types.MissingInvitee`.

## Result family

[`MissingInvitee`](https://edm115.github.io/miniproto/reference/telegram/types/results/missing-invitee.md)

## Relationships

- Result family: [`MissingInvitee`](https://edm115.github.io/miniproto/reference/telegram/types/results/missing-invitee.md)
- Accepted by: [`messages.invitedUsers`](https://edm115.github.io/miniproto/reference/telegram/types/messages/invited-users.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
