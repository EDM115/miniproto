---
title: "account.privacyRules"
description: "Telegram type account.privacyRules returning account.PrivacyRules."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "account.privacyRules"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "account"
layer: 238
schema_source: "tdlib"
constructor_id: "0x50a04e45"
---

## Signature

```tl
account.privacyRules#50a04e45 rules:Vector<PrivacyRule> chats:Vector<Chat> users:Vector<User> = account.PrivacyRules;
```

## Result type

`account.PrivacyRules`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| rules | Vector<PrivacyRule> | — | — |  |
| chats | Vector<Chat> | — | — |  |
| users | Vector<User> | — | — |  |

## Python binding

```python
from miniproto.raw.types import AccountPrivacyRules
```

Public access: `miniproto.raw.types.AccountPrivacyRules`.

## Result family

[`account.PrivacyRules`](/reference/telegram/types/results/account-privacy-rules/)

## Relationships

- Result family: [`account.PrivacyRules`](/reference/telegram/types/results/account-privacy-rules/)
- Returned by: [`account.getPrivacy()`](/reference/telegram/functions/account/get-privacy/), [`account.setPrivacy()`](/reference/telegram/functions/account/set-privacy/)

[Schema sources](/reference/telegram/#provenance)
