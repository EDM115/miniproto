---
title: "passkey"
description: "Telegram type passkey returning Passkey."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "passkey"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x98613ebf"
---

## Signature

```tl
passkey#98613ebf flags:# id:string name:string date:int software_emoji_id:flags.0?long last_usage_date:flags.1?int = Passkey;
```

## Result type

`Passkey`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| id | string | — | — |  |
| name | string | — | — |  |
| date | int | — | — |  |
| software_emoji_id | flags.0?long | flags.0 | — |  |
| last_usage_date | flags.1?int | flags.1 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| software_emoji_id | 0 | Controlled by `flags`; present when this bit is set. |
| last_usage_date | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import Passkey
```

Public access: `miniproto.raw.types.Passkey`.

## Result family

[`Passkey`](/reference/telegram/types/results/passkey/)

## Relationships

- Result family: [`Passkey`](/reference/telegram/types/results/passkey/)
- Accepted by: [`account.passkeys`](/reference/telegram/types/account/passkeys/)
- Returned by: [`account.registerPasskey()`](/reference/telegram/functions/account/register-passkey/)

[Schema sources](/reference/telegram/#provenance)
