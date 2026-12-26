---
title: "account.contentSettings"
description: "Telegram type account.contentSettings returning account.ContentSettings."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "account.contentSettings"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "account"
layer: 238
schema_source: "tdlib"
constructor_id: "0x57e28221"
---

## Signature

```tl
account.contentSettings#57e28221 flags:# sensitive_enabled:flags.0?true sensitive_can_change:flags.1?true = account.ContentSettings;
```

## Result type

`account.ContentSettings`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| sensitive_enabled | flags.0?true | flags.0 | — |  |
| sensitive_can_change | flags.1?true | flags.1 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| sensitive_enabled | 0 | Controlled by `flags`; present when this bit is set. |
| sensitive_can_change | 1 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import AccountContentSettings
```

Public access: `miniproto.raw.types.AccountContentSettings`.

## Result family

[`account.ContentSettings`](/reference/telegram/types/results/account-content-settings/)

## Relationships

- Result family: [`account.ContentSettings`](/reference/telegram/types/results/account-content-settings/)
- Returned by: [`account.getContentSettings()`](/reference/telegram/functions/account/get-content-settings/)

[Schema sources](/reference/telegram/#provenance)
