# Updates and recovery

Source: https://edm115.github.io/miniproto/guides/updates/

An **update** is an event from Telegram. A new message, a button press and a username change can all arrive as updates. A client can also learn about a change through its own RPC reply. miniproto tracks the stream's position and saves that position before delivering events to your code.

## Start with one delivery style

For a bot, register a handler before connecting. For a consumer that controls its own loop, use `iter_updates()`. The two styles can coexist, but their behavior differs under pressure. This example takes one normalized event from a previously authorized session and closes the iterator even if the caller stops early.

```python
from contextlib import aclosing

from miniproto import Client, ClientConfig, Update


async def read_one(config: ClientConfig) -> Update:
    async with Client(config) as client:
        if not await client.is_authorized():
            raise RuntimeError("Sign in first")
        async with aclosing(client.iter_updates()) as events:
            return await anext(events)
```

The first `anext()` activates an iterator. It stays active while you process each result. Multiple iterators compete for the same FIFO queue. A handler-only client skips the unused public queue. An iterator started later cannot retrieve that callback-only history. With no registered handlers, a bounded pre-iteration backlog remains available.  
For a complete handler example that validates the account before replying, see [Handle commands](https://edm115.github.io/miniproto/tutorial/commands.md). Handlers run sequentially in registration-mapping order. Awaiting a slow handler delays the next delivery. Hand off long jobs to a bounded application worker.

## Choose a queue policy

`ClientConfig.update_queue_size` defaults to 1,000 for each bounded intake and normalized event queue. With an active iterator, queue admission precedes handler dispatch. A rejected event can therefore also miss its handler.

| `update_queue_overflow` | When a queue fills                                                                      | When to choose it                                                                                   |
| ----------------------- | --------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------------------- |
| `"drop_oldest"`         | Evict the oldest item to admit the new one. This is the default.                        | You can lose old events and prefer recent state.                                                    |
| `"drop_newest"`         | Reject the arriving item.                                                               | You want to finish queued work first and accept missing later items.                                |
| `"wait"`                | Wait for space.                                                                         | A handler or active iterator regularly makes progress. A stalled iterator can hold up the producer. |
| `"raise"`               | Surface `asyncio.QueueFull`. Handler and background processing failures also propagate. | An operator or supervisor must see the failure and recover explicitly.                              |

Loss at the sender or raw intake can trigger a coalesced request for missing protocol updates. Dropping an event from the public queue after its cursor has committed is different. Telegram may consider that event processed. Choose a policy based on what your application can reconstruct.

## How the client detects a gap

A cursor stores several counters. Each answers a different question about what has already arrived.

| Counter     | Scope                                 | Example                                       |
| ----------- | ------------------------------------- | --------------------------------------------- |
| PTS         | The account's ordinary message stream | A private message or an edit                  |
| QTS         | A separate queue                      | Encrypted events or certain bot notifications |
| Channel PTS | One channel or supergroup             | A channel post                                |
| SEQ         | An update envelope                    | A batch with ordered changes                  |

Suppose the common PTS is 40. An event with `pts=41` and `pts_count=1` fits. An event with `pts=43` and the same count leaves a gap. The manager checks whether another item in the batch can fill it, then requests the missing state when needed. A stale envelope sequence cannot hide a valid new change in an independent counter. Zero-count changes, repeated actions and compact messages require their own identity rules.  
On startup the client loads its saved cursor. A signed-in account with a saved position can request the difference. With no known position it first obtains current state. Missing peers in a compact message, an update-loss signal or 15 minutes without updates can trigger recovery. During login, the intake filters account traffic down to the allowed pre-authorization notifications.

## Recover and resume

Global gaps use [updates.getDifference()](https://core.telegram.org/method/updates.getDifference). A channel gap uses [updates.getChannelDifference()](https://core.telegram.org/method/updates.getChannelDifference) with an addressable channel. The manager persists intermediate pages, checks that cursors advance and follows the server's continuation rules. It can seed missing channel positions from dialogs, channel history or full-channel data. An initial position alone cannot reconstruct earlier unseen history.  
A difference that is too long can reset the synchronization point. An application displaying a historical timeline should reconcile its stored range separately. The client does not infer a read receipt or an open chat window from an event. See [Telegram's update rules](https://core.telegram.org/api/updates).

## Plan for failure

A crash after cursor persistence but before your handler finishes can leave application work missing. Repeated inputs are also possible. Use stable IDs to deduplicate work and a separate way to reconcile missed effects. The [checklist storage lesson](https://edm115.github.io/miniproto/tutorial/storage.md) demonstrates both the value and the limits of idempotency.  
By default, the background dispatcher logs a handler failure and continues with subsequent work. For a supervised callback process, await `client.wait_for_updates()` to observe terminal failures. With `"raise"`, be prepared for an error there and during cleanup.  
An iterator has no end-of-stream sentinel. Cancel any task waiting on the iterator during shutdown, close the iterator and leave the client context. Cancelling a wait on `wait_for_updates()` alone leaves the update manager running. Read [production operation](https://edm115.github.io/miniproto/guides/production-operation.md) for shutdown order and [observability](https://edm115.github.io/miniproto/guides/observability.md) for measurements.
