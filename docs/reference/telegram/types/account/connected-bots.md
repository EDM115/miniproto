---
title: "account.connectedBots"
description: "Telegram type account.connectedBots returning account.ConnectedBots."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "account.connectedBots"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "account"
layer: 238
schema_source: "tdlib"
constructor_id: "0x17d7f87b"
---

## Signature

```tl
account.connectedBots#17d7f87b connected_bots:Vector<ConnectedBot> users:Vector<User> = account.ConnectedBots;
```

## Result type

`account.ConnectedBots`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| connected_bots | Vector<ConnectedBot> | — | — |  |
| users | Vector<User> | — | — |  |

## Python binding

```python
from miniproto.raw.types import AccountConnectedBots
```

Public access: `miniproto.raw.types.AccountConnectedBots`.

## Result family

[`account.ConnectedBots`](/reference/telegram/types/results/account-connected-bots/)

## Relationships

- Result family: [`account.ConnectedBots`](/reference/telegram/types/results/account-connected-bots/)
- Returned by: [`account.getConnectedBots()`](/reference/telegram/functions/account/get-connected-bots/)

[Schema sources](/reference/telegram/#provenance)
