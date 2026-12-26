---
title: "miniproto vs grammers and Auragram"
description: "What changes when the entire receiver lives in Rust? A tiny request, a busy stream and a file transfer give three different answers."
slug: "/blog/miniproto-vs-rust/"
generated: false
template: "splash"
prev: false
next: false
order: 5
date: "2026-12-26"
tags: ["Comparisons", "Rust"]
---

Suppose your Python service already spends most of its time waiting for a database. Moving the whole bot to Rust might buy you a very fast way to wait for the same database. A receiver that checks each update and immediately returns is a different proposition.  
We build miniproto. We wanted to know what we give up by handing Telegram objects back to Python after the native code has finished. We tested miniproto 0.3.0, [grammers 0.12.0](https://docs.rs/grammers-client/0.12.0/grammers_client/) and [Auragram 1.0.1](https://docs.rs/auragram/1.0.1/auragram/).

## Start with a request that fits in 56 bytes

All three libraries built the same `messages.getHistory()` request. Rust’s generated types can represent the peer as an enum. Python passes a generated object to the method constructor. To see the complete Python request without a login, run this code.

```python
from miniproto.raw import functions, types

request = functions.MessagesGetHistory(
    peer=types.InputPeerChannel(channel_id=123, access_hash=456),
    offset_id=51,
    offset_date=0,
    add_offset=0,
    limit=100,
    max_id=0,
    min_id=0,
    hash=0,
)
assert len(request.serialize()) == 56
```

The same request in `grammers-tl-types` 0.12.0 makes the choice of peer explicit.

```rust
use grammers_tl_types::{Serializable, enums, functions, types};

fn main() {
    let request = functions::messages::GetHistory {
        peer: enums::InputPeer::Channel(types::InputPeerChannel {
            channel_id: 123,
            access_hash: 456,
        }),
        offset_id: 51,
        offset_date: 0,
        add_offset: 0,
        limit: 100,
        max_id: 0,
        min_id: 0,
        hash: 0,
    };
    assert_eq!(request.to_bytes().len(), 56);
}
```

In the [benchmark kit](../benchmarks.md#setup) the Python adapter writes a fixture first. Auragram reads the body of this request from the fixture, and grammers builds it as above. Before starting a timer we compare the full encoding from each library, including the four-byte method ID. Matching lengths alone would miss a wrong channel ID.  
Auragram encoded this small object in 16.3 ns, grammers in 78.8 ns and miniproto in 285.2 ns. The three timed loops all used prebuilt inputs. If you wonder why anyone cares about nanoseconds in a Telegram client, try decoding a whole batch before yielding to the next task.

## Give the receiver 2,000 messages

The [replay](../benchmarks.md#traffic) supplied identical boxed updates over a pipe. Each reader checked the IDs, text, peer and entity count. Across ten bursts the time to the last confirmation looked like this.

| Library   | Fast checks | 2 ms pause every tenth message |
| --------- | ----------: | -----------------------------: |
| Auragram  |      1.1 ms |                       492.0 ms |
| grammers  |      4.8 ms |                       494.1 ms |
| miniproto |     12.6 ms |                       515.9 ms |

The fast readers make a compelling case for Rust when a service handles many streams. With a pause, two hundred timer wakeups dominate a burst. The runtimes and OS schedule those wakeups differently. This experiment bypasses each client’s higher-level event machinery.

## Now send half a megabyte

With 512 KiB upload parts the three encoders took roughly 6.1 to 6.3 microseconds each. Most of the input is a single byte buffer. In a separate encrypted download experiment miniproto managed 425 MiB/s on loopback, grammers 377 and Auragram 270. A codec result alone couldn’t predict that ordering.  
I’d look at [grammers’ client and iterator APIs](https://docs.rs/grammers-client/0.12.0/grammers_client/) for an existing Rust application. For a service centered on small raw operations, I’d put [Auragram](https://github.com/irisXDR/Auragram) on the shortlist and test the update kinds I rely on. For a Python application that spends its time on files and already has Python handlers, I’d first try [miniproto’s media workers](./parallel-media.md). The expensive part of a migration is usually everything around the tiny request.
