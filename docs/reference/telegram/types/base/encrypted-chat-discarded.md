---
title: "encryptedChatDiscarded"
description: "Telegram type encryptedChatDiscarded returning EncryptedChat."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "encryptedChatDiscarded"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x1e1c7c45"
---

## Signature

```tl
encryptedChatDiscarded#1e1c7c45 flags:# history_deleted:flags.0?true id:int = EncryptedChat;
```

## Result type

`EncryptedChat`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| history_deleted | flags.0?true | flags.0 | — |  |
| id | int | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| history_deleted | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import EncryptedChatDiscarded
```

Public access: `miniproto.raw.types.EncryptedChatDiscarded`.

## Result family

[`EncryptedChat`](/reference/telegram/types/results/encrypted-chat/)

## Relationships

- Result family: [`EncryptedChat`](/reference/telegram/types/results/encrypted-chat/)
- Related constructors: [`encryptedChat`](/reference/telegram/types/base/encrypted-chat/), [`encryptedChatEmpty`](/reference/telegram/types/base/encrypted-chat-empty/), [`encryptedChatRequested`](/reference/telegram/types/base/encrypted-chat-requested/), [`encryptedChatWaiting`](/reference/telegram/types/base/encrypted-chat-waiting/)
- Accepted by: [`updateEncryption`](/reference/telegram/types/base/update-encryption/)
- Returned by: [`messages.acceptEncryption()`](/reference/telegram/functions/messages/accept-encryption/), [`messages.requestEncryption()`](/reference/telegram/functions/messages/request-encryption/)

[Schema sources](/reference/telegram/#provenance)
