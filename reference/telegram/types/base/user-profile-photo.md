# userProfilePhoto

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/user-profile-photo/

## Signature

```tl
userProfilePhoto#82d1f706 flags:# has_video:flags.0?true personal:flags.2?true photo_id:long stripped_thumb:flags.1?bytes dc_id:int = UserProfilePhoto;
```

## Result type

`UserProfilePhoto`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| has_video | flags.0?true | flags.0 | — |  |
| personal | flags.2?true | flags.2 | — |  |
| photo_id | long | — | — |  |
| stripped_thumb | flags.1?bytes | flags.1 | — |  |
| dc_id | int | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| has_video | 0 | Controlled by `flags`; present when this bit is set. |
| personal | 2 | Controlled by `flags`; present when this bit is set. |
| stripped_thumb | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import UserProfilePhoto
```

Public access: `miniproto.raw.types.UserProfilePhoto`.

## Result family

[`UserProfilePhoto`](https://edm115.github.io/miniproto/reference/telegram/types/results/user-profile-photo.md)

## Relationships

- Result family: [`UserProfilePhoto`](https://edm115.github.io/miniproto/reference/telegram/types/results/user-profile-photo.md)
- Related constructors: [`userProfilePhotoEmpty`](https://edm115.github.io/miniproto/reference/telegram/types/base/user-profile-photo-empty.md)
- Accepted by: [`user`](https://edm115.github.io/miniproto/reference/telegram/types/base/user.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
