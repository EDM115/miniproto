---
title: "Why one message touched 10,000 peers"
description: "Trace a 192-byte push through an encrypted loopback connection and see how a session snapshot dominated delivery time."
slug: /blog/peer-cache/
generated: false
template: splash
prev: false
next: false
order: 1
date: "2026-12-25"
tags: ["Performance", "Storage"]
---

A new message arrived from someone the client already knew. It carried 192 bytes of Telegram data. On a warm session with 10,000 peers, it took about 99 ms to reach the handler. With one saved peer it took about 0.32 ms. The packet was the same size. What changed?

## Follow the state change

Telegram sends user and chat information alongside messages. If the sender's username or access hash changes, the client needs that information for its next reply. It also needs to save its position in Telegram's update stream. A crash between separate writes can make those two views disagree.  
An early 0.3 build preserved the transaction by reading the session, constructing a complete peer collection, applying the observation and serializing the result. Even a lookup for the logged-in user could pay for expanding thousands of unrelated entries. The database in this test was in memory. Faster storage hardware would have left most of the work in place.

## Make the transaction smaller

The current client can request only the account and cursor fields it needs. It indexes a canonical peer snapshot once and supplies a detached selection to the merge operation. The first lookup still pays for checking the data. A later one-user update can use the existing index. In-memory sessions keep a bounded set of changes until rebuilding becomes necessary.  
That leaves a correctness question. What if the lookup races a login change or another writer? The client checks revisions and account identity. An interrupted or incompatible change falls back to rebuilding the relevant index. The transaction publishes its changes only after storage succeeds. A full snapshot remains available for custom storage, an irregular record or a caller explicitly asking for one.

## Measure at the callback

| Operation           |  Peers | Earlier build | Updated build | Peak traced allocation |
| ------------------- | -----: | ------------: | ------------: | ---------------------: |
| Deliver one message |      1 |      0.315 ms |      0.344 ms |        39.3 → 39.2 KiB |
| Deliver one message | 10,000 |     98.940 ms |      0.303 ms |      18,454 → 39.6 KiB |
| Deliver 16 messages | 10,000 |    101.194 ms |      0.590 ms |     18,492 → 144.2 KiB |
| Read 100 messages   |      1 |      1.558 ms |      1.045 ms |      151.2 → 128.3 KiB |
| Read 100 messages   | 10,000 |     73.910 ms |      1.021 ms |     16,883 → 135.0 KiB |

These paired development builds used the **same layer-238 fixtures**, before and after the main optimization pass. The push clock starts when the fake writes an encrypted frame and stops on entry to the last `NewMessage` callback. It includes TCP loopback, authentication, decode, ordering and the awaited in-memory commit. The history clock covers the entire `Client.get_history()` call, including the fake's request handling. Each case observes one existing full user. Client startup, callback work and Telegram's network are excluded.  
Measurements used CPython 3.14.8, uvloop 0.24.0, release Rust extensions and an Apple M5 Max running macOS 27.3. Three alternating process pairs ran ten warmups and 30 timed operations per case. The table shows medians of process medians. A separate tracing pass measured additional Python allocations across both endpoints, excluding earlier session state and native heaps. Some runs overlapped builds on this host.  
The small case was 9% slower in this sample. In a separate one-peer control with eight alternating pairs of 100 timed operations, the medians were 0.309 and 0.295 ms. The small difference changed direction. The large improvement comes from removing a cost that grew with the number of unrelated saved peers.  
Without the native extension, delivering one message with 10,000 saved peers took 99.587 ms before the changes and 0.332 ms after. A 100-message history page took 83.762 and 1.447 ms. These are warm in-memory results on encrypted loopback.

## What about encrypted SQLite?

Encrypted storage keeps a complete authenticated peer row. It can compare unchanged ciphertext in bounded blocks during a cursor-only transaction and authenticate changed data before use. Changing a peer can still require rewriting that row. In a separate storage-only measurement with 10,000 peers, an access-hash update plus a cursor commit fell from 145.2 to 11.5 ms. A full detached backend read took roughly 19 ms in both versions. Those are different operations from the loopback table.

You can [compare the two stores](../benchmarks.md#sessions) with 100 and 10,000 peers. Start with **One peer**, then select **All peers**. The first asks for the address you need to reply. The second asks for every address the client knows.

## Reproduce the workload

From a checkout prepared with `uv sync --group docs`, run

```sh
uv run poe bench-delivery --mode full --runs 30 --json .tmp/delivery.json
uv run poe bench-session-storage --backend both --peers 10000 --runs 5 --json .tmp/storage.json
```

Compare the same commands across builds. Change `--peers` and keep the message count fixed. A growing latency curve on the warm one-message case is a useful reason to inspect the [peer index](../guides/peers.md) and the [storage boundary](../guides/session-security.md).
