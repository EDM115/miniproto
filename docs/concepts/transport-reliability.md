---
title: "Transport, reliability and replay"
description: "Understand the difference between receiving a packet and completing an RPC, and decide how to respond to an uncertain write."
slug: /concepts/transport-reliability/
generated: false
---

Suppose a connection closes just after your bot sends a message. The client knows how many bytes it wrote locally. It may also have an early receipt. The application still needs the method result to know what Telegram accepted.

## Three signals with different meanings

| Signal                          | What you know                                                                                                      |
| ------------------------------- | ------------------------------------------------------------------------------------------------------------------ |
| Transport quick ACK             | Telegram acknowledged an encrypted packet. The RPC can still fail.                                                 |
| MTProto message acknowledgement | The peer has received a message. Service messages and results can also establish receipt.                          |
| RPC result                      | The method returned a value or a specific error. A successful scheduled send may still wait for its delivery date. |

Abridged, intermediate and padded intermediate framing support quick acknowledgements. Full TCP and HTTP do not. Set `quick_ack=True` or pass a `quick_ack_callback` on a supported call. Still await the original coroutine. [Transport selection](../guides/proxies-and-datacenters.md) covers each mode.

## A connection and a session are different

A fresh connection gets fresh framing state. Full TCP uses independent send and receive counters and checks a CRC32. MTProto tracks the authenticated session, salt, message IDs and content-related sequence independently. Recoverable reconnects can preserve this session. A sequence error can require a new one.  
The sender has a single reader. Callers await independently matched results while outgoing state and socket writes are serialized. Do not start a second reader on the same transport. HTTP can have multiple sockets and a long poll for one session. Incoming results are correlated by their MTProto request ID even when a different POST receives them.  
The default connect deadline is 10 seconds, with 30-second read and write deadlines. Request timeouts are separate. A read watchdog looks for inbound progress. Outbound traffic alone cannot prove that a peer is responsive.

## What the sender can repair

- Receipts can share a container with the next request or go out separately. The sender limits a batch to the available payload capacity and 8,192 IDs. A large query can still be sent on its own.
- A valid rejection for a known request can correct the sender's clock or salt. The sender obtains future salts proactively and renews its schedule. Time checks use the adjusted server clock.
- For an authorized retransmission, the original message ID and sequence number are preserved inside a new container. Repeated children are acknowledged without suppressing fresh siblings. A container alias cannot impersonate the original RPC result.
- Unknown incoming constructors can trigger connection reinitialization and update reconciliation. A client cannot decode an entirely new schema by retrying. Check the [supported layer](../reference/telegram/index.md#provenance).

## When a write may have happened

The default replay policy permits selected reads and deduplicated writes such as `messages.sendMessage()` and `messages.sendMedia()` with a stable `random_id`. A name starting with `get` is insufficient. For example, `messages.getBotCallbackAnswer()` actually presses a button.  
If an unsafe request might already have reached Telegram, the caller can receive `AmbiguousRpcResult`. Record the operation as uncertain, consult your own durable state and reconcile against an appropriate read before retrying. Do not generate a fresh random ID for the same logical send. Use `retry=False` to opt out of automatic RPC replay. Only enable `retry=True` for writes with a well-understood idempotency guarantee.  
Timing out or cancelling a sent request can schedule a best-effort `rpc_drop_answer`. The server may already have executed the operation. Cancellation cannot undo the write.

## When the client compresses a request

By default, `TransportConfig.compress_requests=True` lets selected generated text and batch operations use [gzip compression](https://core.telegram.org/api/invoking#data-compression). The sender considers the complete serialized request, including initialization, from 256 bytes upward. It sends a compressed wrapper only when it saves at least 10% after boxing. A large body is sampled first. Upload payloads, login methods, opaque input bytes and payment methods stay out of automatic selection. Use `compress_requests=False` to leave the generated body unchanged.  
A compressed API method still uses the content-related sequence number of its enclosed query. This distinction matters because [the protocol description](https://core.telegram.org/mtproto/description) describes both the even-sequence wrapper rule and the odd-sequence API rule. [TDLib assigns the query sequence before applying gzip](https://github.com/tdlib/td/blob/48b4c4b1aaa24244f6a1795a39c9d33c2e73b06b/td/mtproto/SessionConnection.cpp#L823-L834). During the layer-238 compatibility check the same compressed configuration call received error 35 on an even sequence and succeeded on an odd one. Ordinary service wrappers and ACKs still use their own sequence rules.

## Bounds and invalid input

`TransportConfig.max_payload_size` defaults to 16 MiB. It also bounds decompression of incoming RPC results and pushes. The decoder limits wrapper depth and container entries. It validates container members before committing session changes. Invalid framing, failed message authentication or a malformed compressed payload can terminate the connection and fail pending RPCs.  
The default sender admits 512 outstanding RPCs. A request over the limit raises `PendingRpcLimitExceeded` immediately. Bound application concurrency so health checks and short requests can still run.  
See Telegram's [detailed protocol](https://core.telegram.org/mtproto/description), [service messages](https://core.telegram.org/mtproto/service_messages), [acknowledgement and recovery rules](https://core.telegram.org/mtproto/service_messages_about_messages) and [transport definitions](https://core.telegram.org/mtproto/mtproto-transports).
