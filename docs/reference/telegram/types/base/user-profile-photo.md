---
title: "userProfilePhoto"
description: "Telegram type userProfilePhoto returning UserProfilePhoto."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "userProfilePhoto"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x82d1f706"
---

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

[`UserProfilePhoto`](/reference/telegram/types/results/user-profile-photo/)

## Relationships

- Result family: [`UserProfilePhoto`](/reference/telegram/types/results/user-profile-photo/)
- Related constructors: [`userProfilePhotoEmpty`](/reference/telegram/types/base/user-profile-photo-empty/)
- Accepted by: [`user`](/reference/telegram/types/base/user/)

[Schema sources](/reference/telegram/#provenance)
