---
title: "Two album items, three file references"
description: "Follow FILE_REFERENCE_1_EXPIRED through a two-item Telegram album and see how miniproto renews one document without touching the first video's cover."
slug: /blog/expired-files/
generated: false
template: splash
prev: false
next: false
order: 11
date: "2026-12-26"
tags: ["Media", "Reliability"]
---

You send a video with a custom cover and a second document in a Telegram album. Telegram replies with `FILE_REFERENCE_1_EXPIRED`. Start counting file references from zero and you'll land on the cover photo. Change that one and the next attempt will still carry the expired reference.  
In this offline example from `tests/test_client.py`, the cover and the second document even share a numeric ID and access hash. Search for both numbers and you'll find the cover first.

| Album position | File        |  ID | Access hash | Reference before retry | Reference on retry |
| -------------- | ----------- | --: | ----------: | ---------------------- | ------------------ |
| 0              | Video       |  33 |          41 | `b"unchanged"`         | `b"unchanged"`     |
| 0              | Cover photo |  72 |         -34 | `b"cover"`             | `b"cover"`         |
| 1              | Document    |  72 |         -34 | `b"old"`               | `b"fresh"`         |

The `1` in the error counts **album items**. Telegram uses it as an index into the `multi_media` vector in [`messages.sendMultiMedia()`](https://core.telegram.org/method/messages.sendMultiMedia). A [custom cover](https://core.telegram.org/constructor/inputMediaDocument) belongs to its video's entry. Drop the cover and the second document still occupies position 1.

## Find the field before looking up the file

miniproto 0.3 ships a table of fields that can lead to file references. We generate it from the [pinned Telegram schema](../reference/telegram/index.md#provenance). On a numbered rejection, the client uses the index as soon as it reaches the outer vector. In this example it follows `request.multi_media[1].media.id`.  
That last `id` can be confusing in a debugger. It's an [`InputDocument`](https://core.telegram.org/constructor/inputDocument) with an integer ID of its own, an access hash and some bytes called `file_reference`. Telegram can reject those bytes while the document remains available. Retrying the same request would send the same bytes.  
The index gets us as far as the album item. For position 0, that leaves two candidates. miniproto follows the generated field order and selects the video document. If its cover caused the rejection, the repair can fail. For an [unnumbered rejection](https://core.telegram.org/api/file-references#outgoing-traversers), the client selects the first eligible file in the request.

## Go back to message 7

Before sending the album, the test client reads a page of history. Message 7 contains document 72. Following [Telegram's file reference guidance](https://core.telegram.org/api/file-references), miniproto remembers where it saw the document along with its reference. The cache key includes the file kind, ID and access hash. Photo 72 and document 72 get separate entries.  
In the test, the cache still holds `b"old"`. The client asks [`messages.getMessages()`](https://core.telegram.org/method/messages.getMessages) for message 7 alone. The reply contains the same document with `b"fresh"`. This costs one extra read between album attempts. Neither attempt uploads the video or the document again.  
Suppose someone edits message 7 and replaces the attachment while you're preparing the album. Accepting whatever occupies the message now could send somebody else's edit under your caption. The client checks the source of the reply and matches the file against the original key. It can try another known source for the same document. If none can supply a replacement reference, you get the original RPC error. If the source has become protected, the client drops the entry and stops there.  
For message 7, miniproto keeps enough information to fetch the message and lets the original Python object go. The cache holds up to 1,024 file identities with at most four recent sources apiece. A busy client can evict an entry, and disconnecting clears the cache. Two downloads that hit the same stale entry can share a successful lookup. Each keeps its own thumbnail selection.

## Retry the album with one change

The client copies the document with the new reference, then works back up the path to build a new request. The test checks that the first album item is the **same Python object** and that the caller's original request still serializes to the same bytes. The retry keeps the captions, the second item's spoiler flag and both [`random_id` values](https://core.telegram.org/constructor/inputSingleMedia) that Telegram uses to recognize repeat sends.  
Telegram receives the full album request again. Sending the second item on its own would create a separate message. The client needs an explicit file reference rejection to make this repair. A timeout leaves the outcome uncertain and falls under the [transport retry policy](../concepts/transport-reliability.md).  
Another test puts the same document in both slots with two stale references. The client has seen a fresh value in history, so it can skip the extra read. These are the three attempts the test sender records.

| Attempt | First reference | Second reference | Simulated reply            |
| ------- | --------------- | ---------------- | -------------------------- |
| 1       | `b"first"`      | `b"second"`      | `FILE_REFERENCE_1_INVALID` |
| 2       | `b"first"`      | `b"fresh"`       | `FILE_REFERENCE_0_EXPIRED` |
| 3       | `b"fresh"`      | `b"fresh"`       | Success                    |

Each repair spends one of the two retries available by default. Had the second rejection named position 1 again, the client would have stopped on attempt 2. Each position gets one repair within the shared `max_request_retries` budget. [Wrapped calls and requests authorizing paid delivery](../guides/media.md#handle-an-album-rejection) skip this recovery. To handle rejections yourself, use `await client.invoke(request, refresh_file_references=False)`.

## Replay both cases offline

Run the client tests from a checkout. The sender supplies the Telegram replies, so you can inspect the requests without posting an album.

```sh
uv run pytest -q tests/test_client.py -k 'raw_requests_renew_only or raw_reference_recovery or distinct_album_rejections'
```

Set a breakpoint in `_FileReplySender.request()` and inspect `self.requests` on the last call. In the first example, the only call between the two album attempts asks for message 7.
