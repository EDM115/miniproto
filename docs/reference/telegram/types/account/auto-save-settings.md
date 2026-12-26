---
title: "account.autoSaveSettings"
description: "Telegram type account.autoSaveSettings returning account.AutoSaveSettings."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "account.autoSaveSettings"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "account"
layer: 238
schema_source: "tdlib"
constructor_id: "0x4c3e069d"
---

## Signature

```tl
account.autoSaveSettings#4c3e069d users_settings:AutoSaveSettings chats_settings:AutoSaveSettings broadcasts_settings:AutoSaveSettings exceptions:Vector<AutoSaveException> chats:Vector<Chat> users:Vector<User> = account.AutoSaveSettings;
```

## Result type

`account.AutoSaveSettings`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| users_settings | AutoSaveSettings | — | — |  |
| chats_settings | AutoSaveSettings | — | — |  |
| broadcasts_settings | AutoSaveSettings | — | — |  |
| exceptions | Vector<AutoSaveException> | — | — |  |
| chats | Vector<Chat> | — | — |  |
| users | Vector<User> | — | — |  |

## Python binding

```python
from miniproto.raw.types import AccountAutoSaveSettings
```

Public access: `miniproto.raw.types.AccountAutoSaveSettings`.

## Result family

[`account.AutoSaveSettings`](/reference/telegram/types/results/account-auto-save-settings/)

## Relationships

- Result family: [`account.AutoSaveSettings`](/reference/telegram/types/results/account-auto-save-settings/)
- Returned by: [`account.getAutoSaveSettings()`](/reference/telegram/functions/account/get-auto-save-settings/)

[Schema sources](/reference/telegram/#provenance)
