---
title: "When a speedup misses its target"
description: "Understand how a faster generated Python fallback changed the native TL benchmark and why absolute timings still matter."
slug: /blog/codec/
generated: false
template: splash
prev: false
next: false
order: 7
date: "2026-12-25"
tags: ["Performance", "Schema"]
---

The local release check asks whether native TL dispatch is at least 1.5 times as fast as the generated fallback. In one 256 KiB run, the updated paths both finished before the previous native implementation. The check still failed.

## What the timer includes

One iteration serializes an upload part, serializes `upload.getFile()`, decodes a `FileHash` and decodes a CDN response. The benchmark verifies wire and result parity, warms both paths and alternates their order. The fallback turns off generated native hooks. It can still use native primitives. A completely extension-free interpreter answers a different question.  
Here are measured times per mix from the first optimization pass. Each cell gives native and fallback times in microseconds, in that order.

| Payload |           0.2.0 |       Early 0.3 | Optimized 0.3 snapshot |
| ------- | --------------: | --------------: | ---------------------: |
| 64 KiB  |  6.186 / 13.597 |  6.094 / 12.440 |          3.797 / 4.868 |
| 256 KiB | 13.039 / 30.164 | 13.136 / 29.252 |         8.903 / 10.033 |

The original 256 KiB ratio was about 2.31×. After improving the fallback it was about 1.13×. The native time dropped by about a third. The fallback time dropped by about two thirds.

## Where the next microsecond went

The generated decoder now shares slot setters and specializes runs of fixed-width constructors. For selected hot types the Rust binding populates the generated Python object directly, avoiding an intermediate tuple and a second pass over its fields. A fresh run using 192 mixes in each of 15 alternating rounds gave these medians.

| Payload |  Native | Generated fallback | Ratio | 1.5× check |
| ------- | ------: | -----------------: | ----: | ---------- |
| 64 KiB  | 2.64 µs |            4.10 µs | 1.56× | Passed     |
| 256 KiB | 7.55 µs |            8.96 µs | 1.19× | Missed     |

The 64 KiB smoke workload takes only a few dozen microseconds per batch. Eleven launches of the same build gave ratios between 1.47× and 1.57×, including two below the threshold. The release checker keeps that payload and the same threshold but takes longer samples. CI still runs the short diagnostic.

## Why the last part is difficult

The public upload API returns an immutable encoded frame. The decoded file exposes owned bytes. At 256 KiB, prepending and extracting the payload in two ordinary Python operations took about 6.97 µs on this machine in a separate control. With the 8.96 µs fallback above, the **entire** native mix would need to finish in 5.97 µs to hit 1.5×. The control illustrates the scale of the copies. Other implementations may copy faster.  
You can change either timing below to see how the target moves. The fallback sets the budget for the **whole** native operation.

```python
fallback_us, native_us = 8.96, 7.55
budget_us = fallback_us / 1.5
print(f"Target {budget_us:.2f} µs, missed by {native_us - budget_us:.2f} µs")
# Target 5.97 µs, missed by 1.58 µs
```

Large transfers and object-heavy updates also spend time in different places. In a separate comparison, decoding 32 input users got about twice as fast after the generated decoder learned to read adjacent fixed-width constructors. A heterogeneous history page showed much less change. Returning a borrowed view would change buffer lifetime and memory retention, so it needs a separate API contract and benchmark.

## Don't forget first use

A process that resolves `InputPeerSelf` once doesn't need every neighboring class in its generated shard. Lazy class construction cut the median time for importing the raw types and resolving that one class from 28.43 to 8.99 ms across eleven cold processes per version. Resolving all 2,708 declarations only went from 648 to 600 ms. First use and full-schema throughput are different workloads.

## Run the comparison

```sh
uv run poe bench-tl-fast-paths --mode full --iterations 192 --rounds 15 --payload-bytes 65536 --breakdown --check
uv run poe bench-tl-fast-paths --mode full --iterations 192 --rounds 15 --payload-bytes 262144 --breakdown --check
uv run poe bench-imports
uv run poe bench-delivery --mode full
```

Both TL commands exit unsuccessfully when the relative target is missed. Keep that outcome alongside the separate per-operation timings. These development measurements used an Apple M5 Max, macOS arm64, CPython 3.14.8 and release extensions. Other work was running on the host. A cross-machine comparison needs fresh measurements on both paths.  
See [performance and benchmark interpretation](../guides/performance-and-benchmarks.md) and [how layer 238 is pinned](../reference/telegram/index.md#provenance).
