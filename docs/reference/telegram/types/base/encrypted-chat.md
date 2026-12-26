---
title: "encryptedChat"
description: "Telegram type encryptedChat returning EncryptedChat."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "encryptedChat"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x61f0d4c7"
---

## Signature

```tl
encryptedChat#61f0d4c7 id:int access_hash:long date:int admin_id:long participant_id:long g_a_or_b:bytes key_fingerprint:long = EncryptedChat;
```

## Result type

`EncryptedChat`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| id | int | — | — |  |
| access_hash | long | — | — |  |
| date | int | — | — |  |
| admin_id | long | — | — |  |
| participant_id | long | — | — |  |
| g_a_or_b | bytes | — | — |  |
| key_fingerprint | long | — | — |  |

## Python binding

```python
from miniproto.raw.types import EncryptedChat
```

Public access: `miniproto.raw.types.EncryptedChat`.

## Result family

[`EncryptedChat`](/reference/telegram/types/results/encrypted-chat/)

## Relationships

- Result family: [`EncryptedChat`](/reference/telegram/types/results/encrypted-chat/)
- Related constructors: [`encryptedChatDiscarded`](/reference/telegram/types/base/encrypted-chat-discarded/), [`encryptedChatEmpty`](/reference/telegram/types/base/encrypted-chat-empty/), [`encryptedChatRequested`](/reference/telegram/types/base/encrypted-chat-requested/), [`encryptedChatWaiting`](/reference/telegram/types/base/encrypted-chat-waiting/)
- Accepted by: [`updateEncryption`](/reference/telegram/types/base/update-encryption/)
- Returned by: [`messages.acceptEncryption()`](/reference/telegram/functions/messages/accept-encryption/), [`messages.requestEncryption()`](/reference/telegram/functions/messages/request-encryption/)

[Schema sources](/reference/telegram/#provenance)
