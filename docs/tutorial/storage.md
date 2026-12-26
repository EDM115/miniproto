---
title: "4. Save tasks"
description: "Use a SQLite transaction, a stable task ID and the incoming message ID to make an add command safe to replay."
slug: /tutorial/storage/
generated: false
---

Suppose the bot has already stored `Buy tea` when the connection drops. You reconnect and receive the same incoming message. The user sent one request. The list should contain one task.

## Try a replay

Save `try_storage.py` next to the bot and run `uv run python try_storage.py`. This exercise runs offline in a temporary directory.

```python title="try_storage.py"
from pathlib import Path
from tempfile import TemporaryDirectory

from checklist_bot import Checklist

with TemporaryDirectory() as folder:
    path = Path(folder) / "tasks.sqlite"
    tasks = Checklist(path, bot_id=10, owner=20)
    first = tasks.change(add=(41, "Buy tea"))
    assert tasks.change(add=(41, "Buy tea")) == first

    reopened = Checklist(path, bot_id=10, owner=20)
    assert reopened.change() == first
    task_id, label = first[0]
    print(task_id, label)
    assert reopened.change(done=task_id) == []
    assert reopened.change(add=(41, "Buy tea")) == []
    print(reopened.change(add=(42, "Buy tea")))
```

The first line prints `1 Buy tea`. The final line prints `[(2, 'Buy tea')]`. You can intentionally add identical text twice. Telegram message 41 remains completed and message 42 creates a new task.

## Choose the right ID

| Value    | What it identifies                        | Where it comes from          |
| -------- | ----------------------------------------- | ---------------------------- |
| `bot`    | The signed-in bot                         | A checked bot identity       |
| `owner`  | The allowed private conversation          | Your verified user ID        |
| `source` | One incoming command in that conversation | `message.id`                 |
| `id`     | One durable task                          | SQLite's integer primary key |

The database enforces `UNIQUE(bot, owner, source)`. A completed task keeps its ID and source, and its label becomes SQL `NULL`. A replay therefore has no effect even after completion. If you delete completed rows as part of a retention policy, decide when you can tolerate an old command taking effect again. Clearing a label is a logical edit. It does not erase old disk pages, backups or copies sent in Telegram.

## Commit the change before replying

Read `Checklist.change()` in [the complete program](./source.md). Each call opens a connection, creates the schema on first use and runs one transaction. The database context commits on success and rolls back an exception. `closing` closes the connection afterward. SQL parameters carry text separately from the query.  
For `/add`, validation collapses whitespace and accepts 1–120 characters. The transaction checks for an existing source before enforcing the 20-task limit. This order matters. Replaying a successful request against a full list must still succeed.  
From the async handler, hand the entire operation to a worker with `await asyncio.to_thread(store.change, add=(message.id, label))`. The worker creates and closes its own SQLite connection. Await the result before replying. This small, single-writer design assumes one process and ordered handlers.

## What happens if the reply fails?

The database and Telegram cannot share a transaction. A request may commit even if you never see its response. Send `/list` before repeating `/add`. A newly typed command gets a new message ID and can create a second task.  
For order processing, keep a durable record of pending outbound actions and reconcile it against the service that performs the work. [Update recovery](../guides/updates.md) handles Telegram's protocol state. Your application still owns its effects.  
Next, [put each task ID behind a button](./buttons.md).
