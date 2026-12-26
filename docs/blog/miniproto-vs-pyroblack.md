---
title: "miniproto vs PyroBlack for a media bot"
description: "A transfer test favored miniproto. A busy message handler favored PyroBlack after one cache setting changed. Here’s what happened with the defaults."
slug: "/blog/miniproto-vs-pyroblack/"
generated: false
template: "splash"
prev: false
next: false
order: 3
date: "2026-12-26"
tags: ["Comparisons", "Python"]
---

A media bot has two queues. One fills with bytes for the file you’re sending. The other fills with people asking whether it’s done yet. A fast upload is only half the job.  
We maintain miniproto. We compared 0.3.0 with [PyroBlack 3.1.0](https://pypi.org/project/pyroblack/3.1.0/), a Pyrogram fork with persistent media sessions and an optional native crypto backend. Both Python clients ran with native acceleration.

## One socket, one file part

We requested 512 KiB parts over an encrypted connection. Both clients received the same bytes and compared each part with the fixture. The server ran in another process. We excluded disk access and connection setup.

| Download workload                         |    miniproto |   PyroBlack |
| ----------------------------------------- | -----------: | ----------: |
| Local, one request at a time              | 424.82 MiB/s | 90.14 MiB/s |
| 50 ms round trip, one request             |   9.18 MiB/s |  8.19 MiB/s |
| 50 ms round trip, four requests in flight |  36.26 MiB/s | 32.83 MiB/s |

Adding a network delay narrowed the gap. Overlapping the requests changed both rows much more than switching libraries. Neither client got to choose how many media sessions to open in this test. If you already use PyroBlack’s media pool, measure that pool before using this table to make a migration decision.

## Why the first inbox run failed

The server sent a user record with every ten new messages. We expected 89,000 callbacks. With the default PyroBlack cache writer, the first gap came after message 3,061. The next ID we saw was 3,102. We counted 5,390 callbacks by the end of the run. PyroBlack logged dropped update batches.  
In this version, the [SQLite cache writer](https://github.com/eyMarv/pyroblack/blob/v3.1.0/pyrogram/storage/sqlite_storage.py) groups peer writes and the [session](https://github.com/eyMarv/pyroblack/blob/v3.1.0/pyrogram/session/session.py) bounds pending batches. A fixture that keeps supplying the same sender exercises that path over and over. How often your chats carry fresh peer data matters here.  
For a second experiment we changed one private setting after opening the in-memory store.

```python
# Diagnostic for the PyroBlack 3.1.0 fixture
client.storage.CACHE_WRITE_BATCH_INTERVAL = 0
```

The setting removes the wait before a cache flush. It may raise the number of writes on disk. Check the source of your installed version before trying it outside the fixture.

## Count the messages before timing them

With immediate cache writes, PyroBlack delivered every ID in order. In the fast-handler run it cleared a typical burst in **177 ms** against **282 ms** for miniproto. Its peak resident memory was about **204 MiB** against **80 MiB**. The charts identify this configuration as tuned. The default run has no completion time because thousands of callbacks never arrived.  
If you already maintain Pyrogram handlers, try PyroBlack first and watch queue pressure with your own traffic. For a new file service that has to bound memory across several clients, I’d start with miniproto and set a [shared media budget](../guides/media.md). In either case, measure command latency during a transfer. The [worker experiment](./parallel-media.md) shows why a throughput graph can miss the most annoying part of using a bot.
