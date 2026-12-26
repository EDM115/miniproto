---
title: "stats.loadAsyncGraph"
description: "Telegram function stats.loadAsyncGraph() returning StatsGraph."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "stats.loadAsyncGraph"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "stats"
layer: 238
schema_source: "tdlib"
constructor_id: "0x621d5fa0"
---

## Signature

```tl
stats.loadAsyncGraph#621d5fa0 flags:# token:string x:flags.0?long = StatsGraph;
```

## Result type

`StatsGraph`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| token | string | — | — |  |
| x | flags.0?long | flags.0 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| x | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.functions import StatsLoadAsyncGraph
```

Public access: `miniproto.raw.functions.StatsLoadAsyncGraph`.

## Result family

[`StatsGraph`](/reference/telegram/types/results/stats-graph/)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](/reference/telegram/errors/business-connection-not-allowed/) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`GRAPH_EXPIRED_RELOAD`](/reference/telegram/errors/graph-expired-reload/) | This graph has expired, please obtain a new graph token. |
| 400 | [`GRAPH_INVALID_RELOAD`](/reference/telegram/errors/graph-invalid-reload/) | Invalid graph token provided, please reload the stats and provide the updated token. |
| 400 | [`GRAPH_OUTDATED_RELOAD`](/reference/telegram/errors/graph-outdated-reload/) | The graph is outdated, please get a new async token using stats.getBroadcastStats. |
| 401 | [`AUTH_KEY_UNREGISTERED`](/reference/telegram/errors/auth-key-unregistered/) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`StatsGraph`](/reference/telegram/types/results/stats-graph/)
Known selected constructors: [`statsGraph`](/reference/telegram/types/base/stats-graph/), [`statsGraphAsync`](/reference/telegram/types/base/stats-graph-async/), [`statsGraphError`](/reference/telegram/types/base/stats-graph-error/)

## Availability evidence

- user only

[Schema sources](/reference/telegram/#provenance)
