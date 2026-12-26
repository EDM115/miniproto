---
title: "miniproto under load"
description: "Compare Telegram clients on the same machine. Explore update bursts, memory use, file transfers, request latency and startup costs."
slug: /benchmarks/
template: splash
generated: false
prev: false
next: false
---

We timed a stream of 89,000 messages in four Python clients and replayed the same messages through eleven TL readers. The tests show CPU use, resident memory and time to clear a burst. [Browse the source](https://github.com/EDM115/miniproto/tree/master/examples/benchmarks) or [download the benchmark kit](/benchmarks/miniproto-benchmarks.zip) to run the experiments on your hardware.  
In the file test, miniproto downloaded 512 KiB parts at 424.82 MiB/s on encrypted loopback. With a 50 ms round trip, one request at a time reached 9.18 MiB/s and four overlapping requests reached 36.26 MiB/s.

## How to read these measurements

These are local experiments on an Apple M5 Max running macOS 27.3. We used miniproto 0.3.0 with a release Rust extension, CPython 3.14.8 and uvloop 0.24.0. All workloads use synthetic data except for the explicitly labelled public Telegram calls. A real account adds routing, rate limits and the connection to your data center. See the [benchmark guide](./guides/performance-and-benchmarks.md) to choose a workload or [tglib-bench](https://github.com/rojvv/tglib-bench) for a separate experiment with live transfers.  
We measured the client process separately from the local server. CPU time counts work across the client's threads. One CPU second means one core busy for a second or the same amount of work split between cores. RSS counts memory the operating system keeps resident, including the runtime and shared pages. A higher RSS after traffic stops can reflect memory that an allocator keeps for reuse.  
For a deeper look, read [how a worker affects a small request during a download](./blog/parallel-media.md), [why a single update can touch 10,000 peers](./blog/peer-cache.md) and [what happens when the update queue fills](./blog/update-gaps.md).
