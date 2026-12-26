---
title: "When a worker helps a file transfer"
description: "Compare encrypted loopback throughput, interactive latency and CPU usage as independent media connections share the event loop."
slug: /blog/parallel-media/
generated: false
template: splash
prev: false
next: false
order: 5
date: "2026-12-25"
tags: ["Performance", "Media"]
---

A bot is downloading a file when someone taps a button. The network has room for both requests. The user still waits. What else can delay the answer?

## Follow the loop

A large packet takes CPU time to encrypt, authenticate or decrypt. The native codec can release Python's interpreter lock, which lets other threads run. The event-loop thread that called the codec is still occupied until that call returns. Several independent sockets can therefore queue behind the same thread.  
miniproto can submit large media envelopes to a bounded set of workers. The event loop retains message-ID assignment, session state, acknowledgement decisions and socket writes. The sender checks that the session and connection are still current when a worker finishes. A cancelled operation must never write a stale packet to a replacement connection.

## Vary one thing at a time

The test below compares inline processing with four available workers. Each connection has two outstanding requests to its own local server process. Both paths use the same generated request and check every response. One file part is 512 KiB. At four connections, a timed batch moves 512 MiB.

| Direction | Connections | Inline MiB/s | Workers MiB/s | Client CPU cores, inline → workers |
| --------- | ----------: | -----------: | ------------: | ---------------------------------: |
| Download  |           1 |          840 |           772 |                        0.99 → 0.98 |
| Download  |           2 |          865 |         1,502 |                        1.00 → 1.94 |
| Download  |           4 |          860 |         2,287 |                        1.00 → 3.02 |
| Upload    |           1 |          762 |           755 |                        0.87 → 0.90 |
| Upload    |           2 |          893 |         1,467 |                        0.99 → 1.79 |
| Upload    |           4 |          922 |         2,320 |                        0.99 → 3.07 |

One connection lost download throughput to the worker handoff. Four connections finished about 2.7 times as much download work per second and used about three cores. This is why automatic selection stays inline for a single lane and can use workers for overlapping native media lanes on a multicore host.

## Check what happens to a small RPC

A separate pass issued `updates.getState()` on another connection and measured the extra delay after asking the loop to sleep for one millisecond. Each run collected at least 100 samples of both. The table reports the median of five runs' 99th percentiles for **four media connections**.

| Background work | Timer lateness, inline → workers | Small RPC, inline → workers |
| --------------- | -------------------------------: | --------------------------: |
| Download        |                 2.040 → 0.192 ms |            2.699 → 0.472 ms |
| Upload          |                 2.962 → 0.225 ms |            4.632 → 0.464 ms |

Workers also kept more work active. In a separate tracing pass, peak client Python allocations for the four-connection download rose from 8.10 to 10.05 MiB. Upload peaks rose from 1.48 to 5.04 MiB. Native allocations and server processes are outside those figures.

## Pick a setting

Leave `ClientConfig.media_crypto_workers=None` for automatic selection. Use `0` to keep this work inline, for example on a CPU-constrained host. Use a positive number to test a specific bound. Keep the same request width and byte budget in both runs. A [shared media budget](../guides/media.md#scheduling-and-fairness) controls outstanding bytes independently of CPU parallelism.  
Another reason to measure on your deployment is network latency. A 3 MiB window that completes every 50 ms has a simple upper bound of about 60 MiB/s. Faster encryption cannot fill a link if the client is waiting for its next slot. More connections can add cost or trigger pacing. Respect the server's limits.

## Reproduce

```sh
uv run poe bench-media-envelopes --lanes 1 2 4 --width 2 --rounds 5 --parts 128 --memory --responsiveness --json .tmp/envelopes.json
```

The host was an Apple M5 Max on macOS 27.3 arm64, CPython 3.14.8, uvloop 0.24.0 and a release extension. Each requester warmed up with three parts. The order alternated between rounds. CPU is process time divided by wall time, excluding server CPU. The measurement includes typed file requests, encrypted intermediate TCP, service traffic, response decoding and verification. It excludes login, disk, high-level transfer scheduling, remote latency and Telegram rate limits. These are local codec and sender measurements.
