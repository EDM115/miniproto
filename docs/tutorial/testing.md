---
title: "7. Test a restart"
description: "Exercise the real handler without Telegram and check permissions, replay behavior and persistence across restarts."
slug: /tutorial/testing/
generated: false
---

First test the handler without a server. Then confirm that the real bot keeps its list when you restart it. Use a private test bot for the second part.

## Give the handler a local client

Save `try_handler.py` beside `checklist_bot.py` and run `uv run python try_handler.py`. This client records only the two operations used in this exercise. No secrets or network are needed.

```python title="try_handler.py"
import asyncio
from datetime import UTC, datetime
from pathlib import Path
from tempfile import TemporaryDirectory

from checklist_bot import Checklist, handle
from miniproto import Message, NewMessage, Peer
from miniproto.raw import types


class LocalClient:
    def __init__(self):
        self.replies = []
        self.files = []

    async def send_message(self, peer, text, **options):
        self.replies.append((peer.id, text, options.get("reply_markup")))

    async def send_file(self, peer, data, **options):
        self.files.append((peer.id, options["file_name"], data))


def incoming(user, number, text):
    peer = Peer(id=user, kind="user")
    raw = types.Message(id=number, peer_id=types.PeerUser(user_id=user), date=100, message=text)
    message = Message(id=number, peer=peer, text=text, date=datetime.fromtimestamp(100, UTC), raw=raw)
    return NewMessage(message=message)


async def main():
    client = LocalClient()
    with TemporaryDirectory() as folder:
        path = Path(folder) / "list.sqlite"
        store = Checklist(path, bot_id=10, owner=20)
        await handle(client, store, incoming(30, 1, "/add From a stranger"))
        assert client.replies == []
        command = incoming(20, 1, "/add Buy tea")
        await handle(client, store, command)
        assert client.replies[0][2].rows[0].buttons[0].type.data == b"done:1"

        reopened = Checklist(path, bot_id=10, owner=20)
        await handle(client, reopened, command)
        await handle(client, reopened, incoming(20, 2, "/export"))
        assert client.files == [(20, "checklist.txt", b"[ ] Buy tea\n")]
        print("One task after restart and replay")


asyncio.run(main())
```

The test passes even though two replies were possible. The property we checked is that the **task** was inserted once. This local client doesn't validate the network protocol. In the repository, [the example tests](https://github.com/EDM115/miniproto/blob/master/tests/tooling/test_checklist_bot.py) also use the real `Client` and a synthetic sender to round-trip the generated send, edit, callback and file requests.

## Check a real restart

| Action                                                           | Expected result                                                                   |
| ---------------------------------------------------------------- | --------------------------------------------------------------------------------- |
| Send `/add` without a label.                                     | The bot explains its length limit.                                                |
| Add two tasks, then tap **Done** on the first.                   | The tapped message now shows only the second task, with its original ID.          |
| Stop the bot with Ctrl+C and restart it from the same directory. | The existing bot session opens. `/list` shows the second task.                    |
| Tap the completed task on an older panel.                        | The second task stays open.                                                       |
| Export, then finish the second task and export again.            | The first document contains the task and the second says there are no open tasks. |

## Think through a crash

A crash after SQLite commits and before Telegram replies leaves a saved task with no confirmation. Check `/list`. A crash after Telegram's update cursor commits and before the handler runs can leave a missing task. If you need a guaranteed outcome, reconcile against your own durable records.  
For protocol tests beyond this example, see [testing against a fake Telegram server](../recipes/fake-server-tests.md). Next, [prepare the bot for a longer run](./deploy.md).
