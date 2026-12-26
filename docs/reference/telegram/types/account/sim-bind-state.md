---
title: "account.simBindState"
description: "Telegram type account.simBindState returning account.SimBindState."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "account.simBindState"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "account"
layer: 238
schema_source: "tdlib"
constructor_id: "0x0ea80490"
---

## Signature

```tl
account.simBindState#0ea80490 flags:# bound:flags.0?true primary:flags.1?true weak:flags.2?true required:flags.4?true restricted:flags.5?true until_date:flags.3?int = account.SimBindState;
```

## Result type

`account.SimBindState`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| bound | flags.0?true | flags.0 | — |  |
| primary | flags.1?true | flags.1 | — |  |
| weak | flags.2?true | flags.2 | — |  |
| required | flags.4?true | flags.4 | — |  |
| restricted | flags.5?true | flags.5 | — |  |
| until_date | flags.3?int | flags.3 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| bound | 0 | Controlled by `flags`; present when this bit is set. |
| primary | 1 | Controlled by `flags`; present when this bit is set. |
| weak | 2 | Controlled by `flags`; present when this bit is set. |
| required | 4 | Controlled by `flags`; present when this bit is set. |
| restricted | 5 | Controlled by `flags`; present when this bit is set. |
| until_date | 3 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import AccountSimBindState
```

Public access: `miniproto.raw.types.AccountSimBindState`.

## Result family

[`account.SimBindState`](/reference/telegram/types/results/account-sim-bind-state/)

## Relationships

- Result family: [`account.SimBindState`](/reference/telegram/types/results/account-sim-bind-state/)
- Accepted by: [`updateSimBindState`](/reference/telegram/types/base/update-sim-bind-state/)

[Schema sources](/reference/telegram/#provenance)
