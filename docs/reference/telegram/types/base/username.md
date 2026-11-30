---
title: "username"
description: "Telegram type username returning Username."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "username"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0xb4073647"
---

## Signature

```tl
username#b4073647 flags:# editable:flags.0?true active:flags.1?true deletable:flags.2?true expired:flags.3?true username:string = Username;
```

## Result type

`Username`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| editable | flags.0?true | flags.0 | — |  |
| active | flags.1?true | flags.1 | — |  |
| deletable | flags.2?true | flags.2 | — |  |
| expired | flags.3?true | flags.3 | — |  |
| username | string | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| editable | 0 | Controlled by `flags`; present when this bit is set. |
| active | 1 | Controlled by `flags`; present when this bit is set. |
| deletable | 2 | Controlled by `flags`; present when this bit is set. |
| expired | 3 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import Username
```

Public access: `miniproto.raw.types.Username`.

## Result family

[`Username`](/reference/telegram/types/results/username/)

## Relationships

- Result family: [`Username`](/reference/telegram/types/results/username/)
- Accepted by: [`channel`](/reference/telegram/types/base/channel/), [`updateUserName`](/reference/telegram/types/base/update-user-name/), [`user`](/reference/telegram/types/base/user/)

[Schema sources](/reference/telegram/#provenance)
