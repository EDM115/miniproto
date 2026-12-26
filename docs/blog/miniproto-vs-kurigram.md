---
title: "miniproto vs Kurigram for a chat archive"
description: "The same history boundary has two spellings. Walk through a page of messages, then compare how the two clients behave when new messages arrive."
slug: "/blog/miniproto-vs-kurigram/"
generated: false
template: "splash"
prev: false
next: false
order: 4
date: "2026-12-26"
tags: ["Comparisons", "Python"]
---

A nightly archive saved message 101 as its oldest row. Tomorrow it should start with message 100. If you’re moving between clients, this is a good test to run before you point either one at the database.  
We maintain miniproto. This comparison uses miniproto 0.3.0 and [Kurigram 2.2.28](https://pypi.org/project/Kurigram/2.2.28/), which retains the `pyrogram` import path. Install the two Pyrogram forks in separate environments if you also test PyroBlack.

## The boundary is the interesting part

These helpers take a connected user client and a private chat ID. Our fixture has 100 ordinary messages available below the saved boundary. A real chat can have gaps.

```python
async def older_miniproto(client, chat_id, oldest):
    page = await client.get_history(chat_id, limit=50, offset_id=oldest)
    return [message.id for message in page]


async def older_kurigram(client, chat_id, oldest):
    if oldest <= 1:
        return []
    page = client.get_chat_history(chat_id, limit=50, max_id=oldest - 1)
    return [message.id async for message in page]
```

The first helper asks for entries before `oldest`. The second gives Kurigram the largest ID to include. In the tested release, [the history iterator](https://github.com/kurigram-org/kurigram/blob/main/pyrogram/methods/messages/get_chat_history.py) converts that inclusive upper bound to the wire offset. Both helpers requested offset 101 and returned IDs 100 down to 51 in the fixture.  
The guard handles the end of the archive. For a boundary of 1, subtracting one would give Kurigram a `max_id` of zero. That means “no upper bound” and can send an importer right back to the newest messages.  
Persist the oldest **written** ID after the database commit. If the process crashes halfway through a page, replaying rows with a unique key on chat and message ID costs less than finding a missing page six months later. [Service messages](./client-designs.md) complicate the definition of a page.

## Reading while the inbox fills

The encrypted benchmark made four of these 50-message reads a second while pushing 89,000 new messages. Each client had one handler and an in-memory session. The table shows the time that covered 95% of the reads started during each phase.

| Incoming traffic          | miniproto | Kurigram |
| ------------------------- | --------: | -------: |
| Before the first message  |    2.3 ms |  17.4 ms |
| 2,000 messages per second |   71.2 ms |  11.5 ms |
| Ten bursts of 2,000       |  141.2 ms | 321.7 ms |

Kurigram’s reads held up especially well during the sustained stream. During the bursts the result went the other way. These are separate phases of one run per client, with synthetic user records and no disk writes. The results can help you choose a load test. They don’t forecast your archive’s completion time.

## What would justify a change?

Kurigram is a natural starting point for an application with [Pyrogram-style filters](https://pypi.org/project/Kurigram/2.2.28/) and handlers. The iterator also fits a loop that writes one row at a time. If you need complete raw records alongside normalized messages, try [miniproto’s raw API](../concepts/raw-api.md) and check which message kinds your archive retains. I’d test the resume boundary, an edited caption and a service message before timing a larger import.
