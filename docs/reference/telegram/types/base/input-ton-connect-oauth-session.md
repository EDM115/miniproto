---
title: "inputTonConnectOauthSession"
description: "Telegram type inputTonConnectOauthSession returning InputTonConnectOauthSession."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "inputTonConnectOauthSession"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x629f66ce"
---

## Signature

```tl
inputTonConnectOauthSession#629f66ce session_id:long challenge_answer:bytes body:bytes proof:WalletOwnershipProof = InputTonConnectOauthSession;
```

## Result type

`InputTonConnectOauthSession`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| session_id | long | — | — |  |
| challenge_answer | bytes | — | — |  |
| body | bytes | — | — |  |
| proof | WalletOwnershipProof | — | — |  |

## Python binding

```python
from miniproto.raw.types import InputTonConnectOauthSession
```

Public access: `miniproto.raw.types.InputTonConnectOauthSession`.

## Result family

[`InputTonConnectOauthSession`](/reference/telegram/types/results/input-ton-connect-oauth-session/)

## Relationships

- Result family: [`InputTonConnectOauthSession`](/reference/telegram/types/results/input-ton-connect-oauth-session/)
- Accepted by: [`messages.acceptUrlAuth()`](/reference/telegram/functions/messages/accept-url-auth/)

[Schema sources](/reference/telegram/#provenance)
