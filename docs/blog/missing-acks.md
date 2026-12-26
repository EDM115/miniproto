---
title: "The download that reconnected 838 times"
description: "A 2,000 MiB download kept losing its connection. Following the receipts led to a second bug in the pool that was trying to help."
slug: /blog/missing-acks/
generated: false
template: splash
prev: false
next: false
order: 9
date: "2026-12-26"
tags: ["Media", "Reliability"]
---

A test machine in July took a little under seven minutes to download a 2,000 MiB file from Telegram. Four parallel connections ought to have given it a head start. They finished behind the single connection. The interesting number in the [run log](https://github.com/EDM115/miniproto/blob/8ed6b99eb0909f87a90f604026d956c0ad16adaa/plans/2026-07-06-performance-and-improvement-master-plan.md?plain=1#L13-L28) was **838 reconnects**. That's a lot of introductions to the same server.

## Count the parts

Take the simplest case from the log. At 512 KiB per part, a 2,000 MiB download takes 4,000 successful requests. The client issued 4,115 in one run and built a media connection 65 times. Divide one counter by the other and you get about 63 requests per connection. In a second run, 4,126 requests and 64 builds put the average just over 64.  
Here are the two runs side by side. The last column counts requests, including retries, per media connection built.

| Run    | Requests | Connections built | Requests per connection |
| ------ | -------: | ----------------: | ----------------------: |
| First  |    4,115 |                65 |                    63.3 |
| Second |    4,126 |                64 |                    64.5 |

Averages alone can't tell you when the server closed a socket. They gave us a useful place to look. What state could build up over dozens of replies, then disappear on a new session?

## A receipt that never left

Telegram assigns a message ID to each reply. For a content-related message the recipient owes the sender an [acknowledgement](https://core.telegram.org/mtproto/service_messages_about_messages#acknowledgment-of-message-receipt). One `msgs_ack` service message can carry a whole vector of IDs.  
The early implementation collected the IDs and had a method that sent them. A test called that method and checked the result. The [July investigation](https://github.com/EDM115/miniproto/blob/8ed6b99eb0909f87a90f604026d956c0ad16adaa/plans/2026-07-06-performance-and-improvement-master-plan.md?plain=1#L56-L68) found the missing caller. Once you left the test suite, nobody called `flush_acks()`.  
The plan proposed a ceiling of 64 outstanding replies as an explanation. The two averages were consistent with that theory. They don't establish a Telegram limit, and you don't need to assume one to fix the mistake.

## Follow two requests

Suppose you ask for part 7 and receive a reply with message ID A. The client queues A. When you ask for part 8, miniproto can put two messages in the next encrypted [container](https://core.telegram.org/mtproto/description#message-container).

```text
Outgoing container
├── msgs_ack([A])        receipt for part 7
└── upload.getFile(…)    request for part 8
```

These messages have separate IDs and sequence numbers. You still await a single result. If the packet has room for only some of the receipts, the others keep their place. If the write fails, the sender restores the receipts and their original deadlines.  
At the end of the file, you might never ask for part 9. The sender also has a timer. Its defaults are 16 pending acknowledgements and a maximum age of ten seconds. These are local settings. A busy client can send a receipt much sooner by including it with another request.

## A second problem in the pool

After the first round of fixes, the [single-connection run](https://github.com/EDM115/miniproto/blob/8ed6b99eb0909f87a90f604026d956c0ad16adaa/plans/2026-07-06-performance-and-improvement-master-plan.md?plain=1#L45-L51) used one media sender, with zero reconnects. It still spent 147 seconds following Telegram's wait instructions. Four connections still saw hundreds of socket closures.  
The sender can replace a closed socket and recover eligible requests. During that interval the pool could look at the same sender, see no connection and start building a replacement of its own. A delay intended to pace reconnects made the race easier to hit.  
The pool now asks whether it can **keep the sender**. A sender that can reconnect still owns the pending work. An explicit close or a fatal error gives the pool a reason to replace it. The final four-lane check recorded 393 reconnects, four sender builds and zero lane drops. All 104 part retries matched server waits.  
That last result changed what we'd inspect first on another slow transfer. Count how often your application has to repeat work. A socket closing after you've received a valid reply costs less than losing the reply and rebuilding the sender.

## Try it without a Telegram account

Run the transport tests from the checkout.

```sh
uv run pytest -q tests/test_transport_runtime.py -k 'flushes_acks_automatically or piggybacks_acks or reconnect_skips'
```

The first test issues 200 requests. This time the caller never asks the sender to flush. The test server counts the receipts that arrive on the wire, including the ones tucked into other packets. That's the detail the original test missed.  
For current measurements, [compare the same transfer with and without network delay](../benchmarks.md#transfers). The historical DC4 runs above used a real account and a VPS. The charts use a local server so we can control the delay.
