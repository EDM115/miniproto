---
title: Method FloodWait policy
description: Decide when to let miniproto wait for Telegram and when to hand a delayed request back to your application.
slug: /concepts/floodwait/
generated: false
---

## A FloodWait is Telegram's instruction to pause

Suppose Telegram asks you to wait 12 seconds before requesting more history. If the person using your app can leave that page at any moment, you may want to show a countdown. A background export can afford to wait.  
For ordinary calls, `ClientConfig.flood_sleep_threshold` defaults to `None`. Your application receives a `FloodWait` exception. Set the threshold to 15 seconds and the client can wait out the 12 seconds for you, provided it has another retry available. A 20-second wait still raises the exception. A per-call threshold overrides the client setting. Check the [media guide](../guides/media.md) for the transfer helpers’ own defaults.

## Method-local remembered waits

If you ask for history again five seconds into that pause, the client already knows that seven seconds remain. It checks the remaining wait against the threshold before sending anything. Starting more tasks won’t shorten the deadline.  
Each client keeps up to 512 recent method deadlines by default. It uses a monotonic clock, checks the innermost method in a wrapped call and removes expired entries on lookup. A shorter wait never replaces a longer one that still applies. The cache recognizes `FLOOD_WAIT` and `FLOOD_PREMIUM_WAIT`. A wait for one method leaves unrelated methods available.

## Operational guidance

Keep concurrency bounded. If your application needs to cancel a job, update a progress bar or return control to the caller, handle the exception there. A retry can still receive another wait. Log the method and wait duration without recording credentials or session data. For writes, [keep the request identity stable](./transport-reliability.md#when-a-write-may-have-happened) when Telegram supports deduplication.
