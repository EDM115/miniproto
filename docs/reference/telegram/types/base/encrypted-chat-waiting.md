---
title: "encryptedChatWaiting"
description: "Telegram type encryptedChatWaiting returning EncryptedChat."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "encryptedChatWaiting"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x66b25953"
---

## Signature

```tl
encryptedChatWaiting#66b25953 id:int access_hash:long date:int admin_id:long participant_id:long = EncryptedChat;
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

## Python binding

```python
from miniproto.raw.types import EncryptedChatWaiting
```

Public access: `miniproto.raw.types.EncryptedChatWaiting`.

## Result family

[`EncryptedChat`](/reference/telegram/types/results/encrypted-chat/)

## Relationships

- Result family: [`EncryptedChat`](/reference/telegram/types/results/encrypted-chat/)
- Related constructors: [`encryptedChat`](/reference/telegram/types/base/encrypted-chat/), [`encryptedChatDiscarded`](/reference/telegram/types/base/encrypted-chat-discarded/), [`encryptedChatEmpty`](/reference/telegram/types/base/encrypted-chat-empty/), [`encryptedChatRequested`](/reference/telegram/types/base/encrypted-chat-requested/)
- Accepted by: [`updateEncryption`](/reference/telegram/types/base/update-encryption/)
- Returned by: [`messages.acceptEncryption()`](/reference/telegram/functions/messages/accept-encryption/), [`messages.requestEncryption()`](/reference/telegram/functions/messages/request-encryption/)

[Schema sources](/reference/telegram/#provenance)
