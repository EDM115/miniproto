---
title: "The button you might press twice"
description: "A Telegram method starts with get and still triggers an action. Here’s how a lost reply tests two different parts of the client."
slug: /blog/retry-safety/
generated: false
template: splash
prev: false
next: false
order: 12
date: "2026-12-26"
tags: ["Design", "Reliability"]
---

A user taps a button to confirm a booking. Your client calls [`messages.getBotCallbackAnswer()`](https://core.telegram.org/method/messages.getBotCallbackAnswer), and the socket closes before the reply arrives. Would you call it again?  
That `get` at the front sounds reassuring. In Telegram, this request tells the bot that the user pressed a button. The bot can do real work before you hear back.

## What the library can see

Imagine two runs that end with the same exception.

```text
A  client writes ── connection closes ── server never sees it
B  client writes ── server acts ── connection closes on the reply
```

In A the user still needs a booking. In B another press might create a second one. A successful socket write only tells you that the local networking stack accepted the bytes. A transport receipt can narrow the uncertainty, but you still need the result of the operation.  
Sometimes you can rule out B. If the client fails to connect before submitting anything, the old connection couldn't have sent this request. The [transport tests](https://github.com/EDM115/miniproto/blob/master/tests/test_transport_runtime.py) cover that distinction.

## Two places could decide to retry

An early client attached a retry decision to the outer call. If the request failed, `Client.invoke()` could use that decision to choose whether to try again. A [review of the reconnect path](https://github.com/EDM115/miniproto/blob/8ed6b99eb0909f87a90f604026d956c0ad16adaa/plans/001-prevent-unsafe-rpc-replay.md?plain=1#L16-L36) found another route back onto the wire.  
When several calls share a socket, a connection failure affects all the requests waiting for replies. The sender used to walk the list and send them again on the replacement connection. The client above it could still be waiting for its first attempt to finish. Its careful retry decision never came into play.  
Now the pending request carries the decision with it. After an ambiguous disconnect, the sender can continue a safe read on the new connection. For an unsafe operation it reports `AmbiguousRpcResult`. The application can show the user that confirmation is pending and check the booking before offering another attempt.

Here’s an example for a booking screen. The application supplies the original callback request and a function that records the pending booking. The exception handler never sends a second press.

```python
from miniproto import AmbiguousRpcResult


async def confirm(client, request, booking_id, mark_pending):
    try:
        return await client.invoke(request)
    except AmbiguousRpcResult:
        await mark_pending(booking_id)
        return None
```

The caller can show “Checking your booking” when it receives `None`. Use the booking service’s own identifier for that lookup. A Telegram message ID can identify the button, but it can’t tell you whether the booking succeeded.

## Two identifiers, two jobs

Take a message send. The application has one logical message. Telegram's [`messages.sendMessage()`](https://core.telegram.org/method/messages.sendMessage) accepts a `random_id` to identify that send and prevent the same message from being sent twice. The transport also needs a `msg_id` for the envelope carrying a request.  
After a reconnect you can get a new transport ID while keeping the original `random_id`. The sender tracks the transport IDs associated with one pending result. A late reply to an earlier attempt can still finish the same call. If you rebuild the request with a fresh `random_id`, you've asked Telegram to deliver another message.  
The [plan's rejected alternatives](https://github.com/EDM115/miniproto/blob/8ed6b99eb0909f87a90f604026d956c0ad16adaa/plans/001-prevent-unsafe-rpc-replay.md?plain=1#L76-L89) explain another tempting shortcut. MTProto distinguishes content-related messages for sequence numbering and acknowledgements. A history read and a button press can both need an acknowledgement. They still need different replay decisions.

## Run the failure cases

From the repository root, try the offline cases that close a connection at different points.

```sh
uv run pytest -q tests/test_transport_runtime.py -k 'unsafe_request_after_ambiguous_disconnect or pre_send_reconnect_failure or late_alias_resolves'
```

The first case asks how many requests reached the server. An exception on its own wouldn't prove the client sent the request only once. The last case asks what happens if a reply arrives under the original ID.  
For your own application, pick a write with a consequence you can check. Save the operation identifier before the call. Decide which record you would read to confirm the outcome after a crash. If the service gives you no such record, tell the user what remains uncertain. See [transport reliability](../concepts/transport-reliability.md#when-a-write-may-have-happened) for the controls miniproto exposes.
