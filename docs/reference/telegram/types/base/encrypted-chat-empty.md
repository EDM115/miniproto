---
title: "encryptedChatEmpty"
description: "Telegram type encryptedChatEmpty returning EncryptedChat."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "encryptedChatEmpty"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0xab7ec0a0"
---

## Signature

```tl
encryptedChatEmpty#ab7ec0a0 id:int = EncryptedChat;
```

## Result type

`EncryptedChat`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| id | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import EncryptedChatEmpty
```

Public access: `miniproto.raw.types.EncryptedChatEmpty`.

## Result family

[`EncryptedChat`](/reference/telegram/types/results/encrypted-chat/)

## Relationships

- Result family: [`EncryptedChat`](/reference/telegram/types/results/encrypted-chat/)
- Related constructors: [`encryptedChat`](/reference/telegram/types/base/encrypted-chat/), [`encryptedChatDiscarded`](/reference/telegram/types/base/encrypted-chat-discarded/), [`encryptedChatRequested`](/reference/telegram/types/base/encrypted-chat-requested/), [`encryptedChatWaiting`](/reference/telegram/types/base/encrypted-chat-waiting/)
- Accepted by: [`updateEncryption`](/reference/telegram/types/base/update-encryption/)
- Returned by: [`messages.acceptEncryption()`](/reference/telegram/functions/messages/accept-encryption/), [`messages.requestEncryption()`](/reference/telegram/functions/messages/request-encryption/)

[Schema sources](/reference/telegram/#provenance)
