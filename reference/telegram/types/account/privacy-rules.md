# account.privacyRules

Source: https://edm115.github.io/miniproto/reference/telegram/types/account/privacy-rules/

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

[`account.PrivacyRules`](https://edm115.github.io/miniproto/reference/telegram/types/results/account-privacy-rules.md)

## Relationships

- Result family: [`account.PrivacyRules`](https://edm115.github.io/miniproto/reference/telegram/types/results/account-privacy-rules.md)
- Returned by: [`account.getPrivacy()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/get-privacy.md), [`account.setPrivacy()`](https://edm115.github.io/miniproto/reference/telegram/functions/account/set-privacy.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
