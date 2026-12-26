---
title: "miniproto vs WTelegramClient for a .NET app"
description: "A desktop client and a background worker need different ways to handle updates. Compare the event models and the work behind one file read."
slug: "/blog/miniproto-vs-wtelegram/"
generated: false
template: "splash"
prev: false
next: false
order: 8
date: "2026-12-26"
tags: ["Comparisons", ".NET"]
---

A desktop app needs a new message to appear on screen. A background worker needs the same message to start a job. Both receive an update, but only one of them has to get back onto a UI thread.  
We build miniproto. For a .NET desktop application I’d use [WTelegramClient](https://github.com/wiz0u/WTelegramClient) first. You can keep session ownership and the event subscription in the process that owns the window. For an existing asyncio worker I’d take the same approach in Python with miniproto.

## What arrives at the handler

WTelegramClient exposes an `OnUpdates` event for update batches. Its [examples](https://github.com/wiz0u/WTelegramClient/tree/master/Examples) show how to obtain users and chats alongside those records. A C# application can inspect the batch, resolve the sender and post work to its UI dispatcher.  
Here’s a subscription for a .NET app using WTelegramClient 4.4.14. Pass a function that schedules the display work on the UI thread. The pattern picks out ordinary messages and leaves service actions alone.

```csharp
using TL;

static void Subscribe(WTelegram.Client client, Func<Message, Task> display)
{
    client.OnUpdates += async batch =>
    {
        foreach (var update in batch.UpdateList)
            if (update is UpdateNewMessage { message: Message message })
                await display(message);
    };
}
```

If `display()` waits for the UI to paint, processing the next message in this batch has to wait too. For a busy window, consider handing the renderer a batch of rows together.  
In miniproto you can subscribe to a normalized `NewMessage`. Keep the queue bounded and decide what to do if the renderer or worker falls behind.

```python
import asyncio
from miniproto import NewMessage


def inbox(client):
    queue = asyncio.Queue(maxsize=256)

    @client.on(NewMessage)
    async def receive(event):
        msg = event.message
        if msg is not None:
            await queue.put((msg.peer.kind, msg.peer.id, msg.id, msg.text))

    return queue
```

This callback waits for queue space. A full application queue therefore holds up later callbacks. If the application has to survive a restart, decide when to persist the job and how to deduplicate it before acknowledging success to a user.

## What the measurements cover

| Operation                                        | WTelegramClient 4.4.14 | miniproto 0.3.0 |
| ------------------------------------------------ | ---------------------: | --------------: |
| Fast replay of a 2,000-message burst             |                 1.4 ms |         12.6 ms |
| Read an existing file hash                       |                 158 ns |          194 ns |
| Read a 512 KiB CDN reply into independent memory |               42.35 µs |         6.21 µs |

We built a .NET 11 console process for the [replay and codec experiments](../benchmarks.md#traffic). The C# adapter reads boxed objects through a binary reader. The Python adapter uses the generated miniproto types. Both verified the same message stream. Neither test runs the desktop UI, and the .NET adapter doesn’t participate in our encrypted client comparison.  
If the interface feels slow, time the handoff from the event to the next rendered frame. If the worker feels slow, time the handoff from a file reply to the consumer. Those two traces will tell you which row in this table deserves your attention.
