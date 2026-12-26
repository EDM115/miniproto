---
title: "Which Telegram layer should we speak?"
description: "Follow one channel update through three official schemas, the layer 238 generator and a 28-byte decoding experiment you can run offline."
slug: /blog/layer-upgrade/
generated: false
template: splash
prev: false
next: false
order: 14
date: "2026-12-26"
tags: ["Schema", "Tooling"]
---

Run `types.UpdateChannelTooLong(channel_id=8).serialize()` with miniproto 0.2.0 and you get 16 bytes. Run it again with 0.3.0 and you still get 16 bytes. The first four changed from `5a 4e 4e 0f` to `24 6e 92 97`.  
Telegram added an optional field called `last_message`. We left it out of both calls, yet we can see the effect of that change on the wire. In Telegram's [Type Language](https://core.telegram.org/mtproto/TL-combinators), the first four bytes of a boxed object identify the constructor. The receiver uses that number to pick the code that reads the rest. Telegram gave the new layout a new ID, so even the smallest possible update needs a decoder that knows it.

## Three IDs for one update

Telegram sends [`updateChannelTooLong`](https://core.telegram.org/constructor/updateChannelTooLong) when a client needs to catch up on a channel. Look up that name in the official sources we checked on December 25 and you get three answers.

| Source                      | Constructor ID | What you can learn about the last message        |
| --------------------------- | -------------- | ------------------------------------------------ |
| Telegram's public schema    | `0x108d941f`   | No last-message fields                           |
| Telegram Desktop, layer 237 | `0x0f4e4e5a`   | Its ID and date                                  |
| TDLib, layer 238            | `0x97926e24`   | Its ID and date, plus an optional message object |

Each project publishes its own snapshot. A Telegram API **layer** identifies a version of that schema. During [connection initialization](https://core.telegram.org/api/invoking), miniproto wraps the first ordinary request in `initConnection()` and then `invokeWithLayer()`. Telegram saves the layer for subsequent requests. Advertise 237 with a layer 238 decoder and you can get an `UnknownConstructorError` on an update whose name you recognize.

## Getting the number and the fields from one commit

For layer 234 we took the declarations from TDLib and read the layer number from a comment at the end of Desktop's schema. We rejected any disagreement about a shared declaration. With the December inputs that rule would have stopped the upgrade. Of 2,698 declarations the two clients shared, [three differed](../reference/telegram/index.md#source-diff-notes).  
We now look up the last commit on TDLib's `master` branch that changed [`telegram_api.tl`](https://raw.githubusercontent.com/tdlib/td/48b4c4b1aaa24244f6a1795a39c9d33c2e73b06b/td/generate/scheme/telegram_api.tl). We fetch both that file and [`Version.h`](https://raw.githubusercontent.com/tdlib/td/48b4c4b1aaa24244f6a1795a39c9d33c2e73b06b/td/telegram/Version.h) at the resulting commit. Even if someone pushes a change between downloads, we get the `MTPROTO_LAYER` value that went with those declarations. For this upgrade it was 238.  
Desktop still gives us an independent check. At matching layers we reject differences in shared signatures before writing any files. We compare field order and flag bits as well as IDs. The two versions of `authorization`, for example, share an ID even though Desktop includes a flag called `sim_bind_primary` that TDLib omits. At different layers we record both signatures in `tools/schema/schema-source-diff.json` for review.  
Picking the highest layer would give us the same answer this time. To catch that shortcut in `tests/tooling/test_schema_update.py`, we give Desktop layer 228 and run the same disagreement with TDLib at 227 and 229. We expect TDLib's declaration in both cases.

## Finding the Python class

To fill gaps in TDLib's descriptions we consult Desktop's comments, then Telegram's public JSON. We combine that prose with TDLib's field definitions in `tools/schema/schema.json` and keep the original TL file alongside it.  
From this local copy we generate Python classes, type stubs and a registry that maps IDs to class names. We also generate the layer constant used during initialization and refresh the [Rust fast paths](./codec.md) for selected declarations. Run `uv run poe schema-generate --check` to compare the generated output with the local inputs offline.  
Try tracing our update through the registry. We split type definitions across 64 Python modules using the low six bits of the ID. For layer 238, `0x97926e24 & 63` gives 36. Open `src/miniproto/raw/_types_shards/bucket_36.py` and look for `UpdateChannelTooLong`. On first use we construct that class and cache it. The other classes in the module can wait.

## Decode 28 bytes

Start with bytes you can check against the [layer 238 declaration](../reference/telegram/types/base/update-channel-too-long.md). Using a fixed input catches a mistake that a round trip can hide if the encoder and decoder both put a field in the wrong place. Run this in a Python shell with miniproto 0.3.0.

```python
from miniproto.raw import types
from miniproto.tl import decode_object

wire = bytes.fromhex("246e9297 04000000 0800000000000000 84caa690 00000000 05000000")
update, end = decode_object(wire, expected_type="Update")
assert end == len(wire) == 28
assert update == types.UpdateChannelTooLong(channel_id=8, last_message=types.MessageEmpty(id=5))
assert update.serialize() == wire
```

Read the first group in little-endian order and you get `0x97926e24`. The next group is the flags word. Its value is four, so bit 2 is set. After the eight-byte channel ID, we go straight to the nested [`MessageEmpty`](../reference/telegram/types/base/message-empty.md) with its own constructor ID, flags and message ID.  
Change `04000000` to `00000000` and run the decode again. The first assertion fails. With bit 2 clear the decoder stops at byte 16, leaving 12 bytes for whoever reads the next object. That's why we check the offset.

## Catching up on the channel

The TL declaration tells us how to read a message. We still have to decide what to do with it. A `last_message` can carry a photo, for instance. In `tests/test_file_references.py` we give the cache a channel photo change from message 5 in channel 8. We then put a message from channel 8 inside a notification for channel 9. To [renew the photo reference](../guides/media.md#renew-an-expired-reference), the client must still request message 5 from channel 8.  
That one message tells us nothing about what happened before the photo change. In `tests/test_updates.py` we start with a saved channel position (`pts`) of 10 and a notification reporting 12. The client asks Telegram for the difference starting at 10. Starting at 12 would skip the very updates we came back for.
