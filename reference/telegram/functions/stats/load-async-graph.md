# stats.loadAsyncGraph()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/stats/load-async-graph/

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

[`StatsGraph`](https://edm115.github.io/miniproto/reference/telegram/types/results/stats-graph.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`GRAPH_EXPIRED_RELOAD`](https://edm115.github.io/miniproto/reference/telegram/errors/graph-expired-reload.md) | This graph has expired, please obtain a new graph token. |
| 400 | [`GRAPH_INVALID_RELOAD`](https://edm115.github.io/miniproto/reference/telegram/errors/graph-invalid-reload.md) | Invalid graph token provided, please reload the stats and provide the updated token. |
| 400 | [`GRAPH_OUTDATED_RELOAD`](https://edm115.github.io/miniproto/reference/telegram/errors/graph-outdated-reload.md) | The graph is outdated, please get a new async token using stats.getBroadcastStats. |
| 401 | [`AUTH_KEY_UNREGISTERED`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-key-unregistered.md) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`StatsGraph`](https://edm115.github.io/miniproto/reference/telegram/types/results/stats-graph.md)
Known selected constructors: [`statsGraph`](https://edm115.github.io/miniproto/reference/telegram/types/base/stats-graph.md), [`statsGraphAsync`](https://edm115.github.io/miniproto/reference/telegram/types/base/stats-graph-async.md), [`statsGraphError`](https://edm115.github.io/miniproto/reference/telegram/types/base/stats-graph-error.md)

## Availability evidence

- user only

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
