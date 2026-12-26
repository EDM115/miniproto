---
title: "miniproto vs mtcute, MTKruto and Teleproto"
description: "A browser client, a GramJS migration and a Python job runner have different requirements. Here’s where the runtimes matter."
slug: "/blog/miniproto-vs-typescript/"
generated: false
template: "splash"
prev: false
next: false
order: 6
date: "2026-12-26"
tags: ["Comparisons", "TypeScript"]
---

Where does the Telegram session live? In a browser extension, the answer can settle the library question before you run a single benchmark. In a backend service, the answer might depend on who owns the job queue.  
We maintain miniproto, an async Python library with a Rust extension. For this comparison we used mtcute 0.32.9, MTKruto 0.224.1 and Teleproto 1.237.1 on Node.js 26. The Node results don’t describe browser performance.

## The same job in three JavaScript projects

- **[mtcute](https://github.com/mtcute/mtcute)** supports several runtimes and lets you supply networking and storage implementations. I’d investigate it first if the same TypeScript code has to work with a browser store and a Node service.
- **[MTKruto](https://github.com/MTKruto/MTKruto)** offers middleware. A project that already organizes routing and access checks as a chain of middleware can keep that structure close to the Telegram client.
- **[Teleproto](https://github.com/sanyok12345/teleproto)** documents migration from GramJS, including session strings and changes to proxy configuration. If you already have GramJS sessions, test that path with a disposable login before budgeting a rewrite.

A small porting detail is easy to miss. Telegram uses 64-bit identifiers, and the adapters in the [benchmark kit](../benchmarks.md#setup) represent them differently. These are three ways our adapters describe the same input channel.

| Library   | Channel ID field         | Access hash field                  |
| --------- | ------------------------ | ---------------------------------- |
| mtcute    | `channelId: 123`         | `accessHash: Long.fromNumber(456)` |
| MTKruto   | `channel_id: 123n`       | `access_hash: 456n`                |
| Teleproto | `channelId: bigInt(123)` | `accessHash: bigInt(456)`          |

We chose small values so you can check the encoded bytes by hand. Keep a real access hash in its original representation. Converting a large value to `Number` before wrapping it can lose bits.  
For a service that already handles work in Python, miniproto lets you keep the same event loop, deployment and tracing code. Adding a separate Node process would introduce another queue and a session owner to coordinate.

## A byte buffer with a long memory

Suppose a parser returns a small slice of a large network packet. Holding on to the slice can keep the whole packet alive. This matters when you put parsed messages on an application queue.

```js
const packet = Buffer.alloc(512 * 1024)
const view = packet.subarray(0, 32)
const saved = Buffer.from(view)
packet.fill(1)
console.log(view[0], saved[0]) // 1 0
```

A view is convenient while handling the original packet. A copy lets you change or release the packet independently. Our [codec test](../benchmarks.md#codecs) required independent output. When a reader returned a view into the source packet, we timed the copy as well.

## What the clients actually did

| Client    | Median burst in raw replay | Read a 512 KiB CDN reply |
| --------- | -------------------------: | -----------------------: |
| mtcute    |                     1.9 ms |                  8.75 µs |
| Teleproto |                     4.1 ms |                 10.52 µs |
| miniproto |                    12.6 ms |                  6.21 µs |
| MTKruto   |                    13.6 ms |                 11.46 µs |

The first column measures an ordered reader checking 2,000 messages. The second isolates decoding one large reply. mtcute led this group on the first task. miniproto completed the large read in less time. Only mtcute and miniproto from this table have adapters in our encrypted transfer comparison.  
If I were starting a browser extension I’d prototype the storage layer and reconnection behavior in TypeScript. For a Python worker that downloads and processes files I’d first measure how long the worker spends waiting for Telegram, writing to disk and processing each chunk. The five microseconds between two decoders may disappear in the first disk write.
