---
title: "Catching a gap after the last update"
description: "Drop three Telegram envelopes from a one-slot queue and follow the recovery request. Then move the overflow past the session write and see what your bot misses."
slug: /blog/update-gaps/
generated: false
template: splash
prev: false
next: false
order: 13
date: "2026-12-26"
tags: ["Updates", "Reliability"]
---

Your bot has saved sequence number 0. It receives envelope 1, checks that 1 follows 0 and goes back to waiting. Three envelopes have gone missing.  
You can stare at that `1` all afternoon and find no gap. To see the loss, you need to watch the queue while the bot is busy.

## Four envelopes, one slot

In the offline test, we give the raw update queue one slot and feed it four `Updates` envelopes before the background task gets a turn. Each envelope has a sequence number, `seq`, and an empty list of updates. The empty lists help isolate the bug. No message inside an envelope can supply a second clue about the missing traffic.  
Run the same burst with each drop policy. Each cell shows the sequence number left in the queue.

| Incoming envelope | `drop_oldest` | `drop_newest` |
| ----------------- | ------------- | ------------- |
| 1                 | 1             | 1             |
| 2                 | 2             | 1             |
| 3                 | 3             | 1             |
| 4                 | 4             | 1             |

With the default `drop_oldest`, the background task picks up 4. It expected 1. [Telegram's sequence rules](https://core.telegram.org/api/updates) give it enough information to ask for the missing changes.  
Switch to `drop_newest` and the task picks up 1. Envelope 5 might never arrive. The 0.3 client checks for missing updates after 15 minutes of silence. We can save the wait by acting as soon as the queue rejects envelope 2.

## One flag outside the queue

In 0.2, the queue helper recorded a metric for a dropped item and applied the configured policy. In 0.3, `_offer_queue()` also calls `_request_difference()` when either policy drops raw input. For a running client with a known account position, that sets a flag called `_difference_needed`.  
Try adding a fifth item to the full queue to report the loss. With `drop_newest`, you'd drop the report too. The flag takes no queue slot. All three drops set the same flag, and the task that drains the queue checks it before processing the next batch.  
The task clears the flag and puts an `UpdatesTooLong()` object at the front of the batch unless one is there already. Telegram sends [updatesTooLong](https://core.telegram.org/constructor/updatesTooLong) when it has too much pending work to push over the connection. Here miniproto creates the object locally to use the same recovery code.  
In the test, the session starts at `pts=10` for ordinary messages and `qts=4` for the secondary stream. Both runs make one [updates.getDifference()](https://core.telegram.org/method/updates.getDifference) request with those counters and the saved date. The fake server returns message 18 and a new position of `pts=11`, `qts=5`, `seq=4`. The iterator yields message 18. You can tell it came from recovery because all four envelopes were empty.  
For a control, we repeated the burst with a no-op in place of `_request_difference` on the fake client's update manager. With `drop_oldest`, the sequence check still led us to message 18. With `drop_newest`, the client made zero requests and stopped at `seq=1`. Testing the default policy alone would have missed the bug.

## A disconnect on page two

One flag can lead to several requests. Telegram can return a slice of the difference with an intermediate position. A separate test breaks the connection between pages and records the `pts` on each request.

| Request     | Starting `pts` | Result                                       |
| ----------- | -------------- | -------------------------------------------- |
| First page  | 10             | Message 8 and an intermediate position of 11 |
| Second page | 11             | Connection error                             |
| Retry       | 11             | Message 9 and a final position of 12         |

Before asking for page two, miniproto saves position 11 and records how many events in the batch that write covers. The second number matters. Starting the retry at 11 means the server can skip message 8. If the client discarded the whole batch on error, nobody would deliver it.  
The background task keeps the events up to that checkpoint for dispatch and retries the interrupted work. The test puts a channel notification in front of the recovery request, so it checks the order across the batch too. The iterator gets the notification, then message 8, then message 9.

## Move the overflow past the write

The public queue holds events for `client.iter_updates()`. Give it one slot and select `"raise"`. Leave message 1 waiting for the iterator. As message 2 arrives, miniproto saves `pts=2` and tries to put the event in the occupied slot. Your call to `client.wait_for_updates()` raises `asyncio.QueueFull`.  
In this test we take message 1 out, restart the background task and feed it message 2 again. The duplicate check suppresses it. The next message the iterator sees is 3. The session records how far miniproto got through Telegram's stream, even if your application missed a command.  
Adding a callback alongside an active iterator won't catch a rejected event. The manager tries to put each event in the public queue before calling handlers. In a separate test with `drop_newest`, both the iterator and the callback get the first message and miss the second. A bot that uses handlers alone skips the public queue.  
If you need to account for each command, keep a record of the ones you applied and a way to reconcile missed work. The [checklist bot](../tutorial/storage.md) uses the incoming message ID within one conversation to make a repeat safe. The [queue policy guide](../guides/updates.md) covers the cost of waiting for space.

## Run the traces

From a checkout prepared with `uv sync --group docs`, run these cases without Telegram credentials.

```sh
uv run pytest -q tests/test_updates.py -k 'raw_queue_overflow or partial_background_recovery or background_iterator_failure or update_queue_drop_newest'
```
