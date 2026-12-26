---
title: "miniproto vs gotd for a Go service"
description: "A Go team already has cancellation, logging and worker pools. Should it add a Python service to handle Telegram?"
slug: "/blog/miniproto-vs-gotd/"
generated: false
template: "splash"
prev: false
next: false
order: 7
date: "2026-12-26"
tags: ["Comparisons", "Go"]
---

A Go service accepts an export job. A customer cancels it while Telegram is still sending the file. Which code notices the cancellation, and which code cleans up the partial download? This is the question I’d ask before choosing a client.  
We maintain miniproto. If the rest of the service is already in Go, I’d start with [gotd](https://github.com/gotd/td). Its generated `tg` package, context-aware calls and middleware fit the code that already owns the request. We used gotd 0.180.0 and miniproto 0.3.0 in the comparison.

## Keep the job’s lifetime visible

Here’s the shape of the lookup in Go. The caller decides the deadline and passes the same context to the RPC. The request asks Telegram for the current update counters.

```go
func state(ctx context.Context, api *tg.Client) (*tg.UpdatesState, error) {
    return api.UpdatesGetState(ctx)
}
```

In a Python worker, an asyncio timeout scopes the same operation. Both examples assume an authorized client.

```python
import asyncio
from miniproto.raw import functions


async def state(client):
    async with asyncio.timeout(5):
        return await client.invoke(functions.UpdatesGetState())
```

Either deadline tells the caller to stop waiting. For a write, cancellation alone cannot tell you whether Telegram received it. Read [the retry example](./retry-safety.md) before wiring a failed job back into a queue.

## Two useful measurements

In our [raw replay](../benchmarks.md#traffic) gotd confirmed a typical 2,000-message burst in 1.3 ms and miniproto in 12.6 ms. Peak process memory in those runs was 13.9 and 30.6 MiB respectively. The Go program makes a good candidate for a small receiver. Neither figure includes the production session manager.  
The [upload encoder](../benchmarks.md#codecs) tells a different story. To produce an independent 512 KiB request buffer each time, miniproto took 6.26 µs and gotd took 21.43 µs. A Go application that reuses buffers is asking a different question. Try that change in the downloadable adapter if it matches what you deploy.

## Where I’d draw the boundary

For an existing Go service, [gotd’s generated API](https://pkg.go.dev/github.com/gotd/td@v0.180.0/tg) removes a process boundary. For a Python pipeline that already owns media processing, miniproto can share a [byte budget](../guides/media.md) across tasks without another service. If neither language is fixed, measure the entire export, including cancellation and cleanup halfway through a file. We haven’t measured gotd’s encrypted transfer path here.
