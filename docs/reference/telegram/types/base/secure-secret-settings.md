---
title: "secureSecretSettings"
description: "Telegram type secureSecretSettings returning SecureSecretSettings."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "secureSecretSettings"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 234
schema_source: "tdlib"
constructor_id: "0x1527bcac"
---

## Signature

```tl
secureSecretSettings#1527bcac secure_algo:SecurePasswordKdfAlgo secure_secret:bytes secure_secret_id:long = SecureSecretSettings;
```

## Result type

`SecureSecretSettings`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| secure_algo | SecurePasswordKdfAlgo | — | — |  |
| secure_secret | bytes | — | — |  |
| secure_secret_id | long | — | — |  |

## Python binding

```python
from miniproto.raw.types import SecureSecretSettings
```

Public access: `miniproto.raw.types.SecureSecretSettings`.

## Result family

[`SecureSecretSettings`](/reference/telegram/types/results/secure-secret-settings/)

## Relationships

- Result family: [`SecureSecretSettings`](/reference/telegram/types/results/secure-secret-settings/)
- Accepted by: [`account.passwordInputSettings`](/reference/telegram/types/account/password-input-settings/), [`account.passwordSettings`](/reference/telegram/types/account/password-settings/)

[Schema sources](/reference/telegram/#provenance)
