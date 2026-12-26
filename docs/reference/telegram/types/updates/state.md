---
title: "updates.state"
description: "Telegram type updates.state returning updates.State."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "updates.state"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "updates"
layer: 238
schema_source: "tdlib"
constructor_id: "0xa56c2a3e"
---

## Signature

```tl
updates.state#a56c2a3e pts:int qts:int date:int seq:int unread_count:int = updates.State;
```

## Result type

`updates.State`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| pts | int | — | — |  |
| qts | int | — | — |  |
| date | int | — | — |  |
| seq | int | — | — |  |
| unread_count | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import UpdatesState
```

Public access: `miniproto.raw.types.UpdatesState`.

## Result family

[`updates.State`](/reference/telegram/types/results/updates-state/)

## Relationships

- Result family: [`updates.State`](/reference/telegram/types/results/updates-state/)
- Accepted by: [`messages.peerDialogs`](/reference/telegram/types/messages/peer-dialogs/), [`updates.difference`](/reference/telegram/types/updates/difference/), [`updates.differenceSlice`](/reference/telegram/types/updates/difference-slice/)
- Returned by: [`updates.getState()`](/reference/telegram/functions/updates/get-state/)

[Schema sources](/reference/telegram/#provenance)
