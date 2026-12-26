# groupCallDonor

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/group-call-donor/

## Signature

```tl
groupCallDonor#ee430c85 flags:# top:flags.0?true my:flags.1?true peer_id:flags.3?Peer stars:long = GroupCallDonor;
```

## Result type

`GroupCallDonor`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| top | flags.0?true | flags.0 | — |  |
| my | flags.1?true | flags.1 | — |  |
| peer_id | flags.3?Peer | flags.3 | — |  |
| stars | long | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| top | 0 | Controlled by `flags`; present when this bit is set. |
| my | 1 | Controlled by `flags`; present when this bit is set. |
| peer_id | 3 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import GroupCallDonor
```

Public access: `miniproto.raw.types.GroupCallDonor`.

## Result family

[`GroupCallDonor`](https://edm115.github.io/miniproto/reference/telegram/types/results/group-call-donor.md)

## Relationships

- Result family: [`GroupCallDonor`](https://edm115.github.io/miniproto/reference/telegram/types/results/group-call-donor.md)
- Accepted by: [`phone.groupCallStars`](https://edm115.github.io/miniproto/reference/telegram/types/phone/group-call-stars.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
