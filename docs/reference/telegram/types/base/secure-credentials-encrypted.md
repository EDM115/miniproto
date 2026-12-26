---
title: "secureCredentialsEncrypted"
description: "Telegram type secureCredentialsEncrypted returning SecureCredentialsEncrypted."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "secureCredentialsEncrypted"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x33f0ea47"
---

## Signature

```tl
secureCredentialsEncrypted#33f0ea47 data:bytes hash:bytes secret:bytes = SecureCredentialsEncrypted;
```

## Result type

`SecureCredentialsEncrypted`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| data | bytes | — | — |  |
| hash | bytes | — | — |  |
| secret | bytes | — | — |  |

## Python binding

```python
from miniproto.raw.types import SecureCredentialsEncrypted
```

Public access: `miniproto.raw.types.SecureCredentialsEncrypted`.

## Result family

[`SecureCredentialsEncrypted`](/reference/telegram/types/results/secure-credentials-encrypted/)

## Relationships

- Result family: [`SecureCredentialsEncrypted`](/reference/telegram/types/results/secure-credentials-encrypted/)
- Accepted by: [`account.acceptAuthorization()`](/reference/telegram/functions/account/accept-authorization/), [`messageActionSecureValuesSentMe`](/reference/telegram/types/base/message-action-secure-values-sent-me/)

[Schema sources](/reference/telegram/#provenance)
