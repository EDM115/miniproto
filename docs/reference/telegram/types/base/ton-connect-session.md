---
title: "tonConnectSession"
description: "Telegram type tonConnectSession returning TonConnectSession."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "tonConnectSession"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x126556c6"
---

## Signature

```tl
tonConnectSession#126556c6 flags:# pending:flags.0?true closing:flags.1?true closed:flags.2?true id:long dapp_client_id:string client_id:flags.3?string nonce:bytes manifest:flags.4?TonConnectManifest manifest_error:flags.5?int date:int = TonConnectSession;
```

## Result type

`TonConnectSession`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| pending | flags.0?true | flags.0 | — |  |
| closing | flags.1?true | flags.1 | — |  |
| closed | flags.2?true | flags.2 | — |  |
| id | long | — | — |  |
| dapp_client_id | string | — | — |  |
| client_id | flags.3?string | flags.3 | — |  |
| nonce | bytes | — | — |  |
| manifest | flags.4?TonConnectManifest | flags.4 | — |  |
| manifest_error | flags.5?int | flags.5 | — |  |
| date | int | — | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| pending | 0 | Controlled by `flags`; present when this bit is set. |
| closing | 1 | Controlled by `flags`; present when this bit is set. |
| closed | 2 | Controlled by `flags`; present when this bit is set. |
| client_id | 3 | Controlled by `flags`; present when this bit is set. |
| manifest | 4 | Controlled by `flags`; present when this bit is set. |
| manifest_error | 5 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import TonConnectSession
```

Public access: `miniproto.raw.types.TonConnectSession`.

## Result family

[`TonConnectSession`](/reference/telegram/types/results/ton-connect-session/)

## Relationships

- Result family: [`TonConnectSession`](/reference/telegram/types/results/ton-connect-session/)
- Accepted by: [`updateWalletTonConnectSession`](/reference/telegram/types/base/update-wallet-ton-connect-session/), [`wallet.tonConnectPending`](/reference/telegram/types/wallet/ton-connect-pending/), [`wallet.tonConnectSessions`](/reference/telegram/types/wallet/ton-connect-sessions/)
- Returned by: [`wallet.tonConnectCreateSession()`](/reference/telegram/functions/wallet/ton-connect-create-session/)

[Schema sources](/reference/telegram/#provenance)
