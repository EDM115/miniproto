# The complete bot

Source: https://edm115.github.io/miniproto/tutorial/source/

[Download checklist_bot.py](https://edm115.github.io/miniproto/examples/checklist_bot.py) and run `uv run python checklist_bot.py --demo` from the directory containing it. This mode works without Telegram. The [first lesson](https://edm115.github.io/miniproto/tutorial/run-locally.md) covers installation and the [second lesson](https://edm115.github.io/miniproto/tutorial/connect.md) sets up private access.  
The program uses `Checklist.change()` for the data, `panel()` for the keyboard, `handle()` for commands and `handle_button()` for taps. `serve()` owns the connection. `demo()` runs locally. The source below comes from the same file as the download.

## checklist_bot.py

```python
"""Private checklist bot for the miniproto tutorial. Run with --demo for an offline walkthrough."""

from __future__ import annotations

import argparse
import asyncio
import logging
import os
import re
import sqlite3
import tempfile
from contextlib import closing, suppress
from dataclasses import dataclass
from pathlib import Path

from miniproto import Client, ClientConfig, FloodWait, NewMessage, Peer, RpcError, Update, event_loop
from miniproto.raw import functions, types

HELP = "Use /add Buy tea to add a task, /list to see open tasks, or /export for a text file."
MAX_OPEN = 20
VISIBLE = 8
DATA = Path(".checklist")


@dataclass(frozen=True)
class Checklist:
    """Keep task data separate from the encrypted Telegram session."""

    path: Path
    bot_id: int
    owner: int

    def change(self, *, add: tuple[int, str] | None = None, done: int | None = None) -> list[tuple[int, str]]:
        """Apply one command transactionally, then return the open tasks in creation order."""
        with closing(sqlite3.connect(self.path, autocommit=False)) as db, db:
            db.execute("""
                CREATE TABLE IF NOT EXISTS tasks (
                    id INTEGER PRIMARY KEY AUTOINCREMENT,
                    bot INTEGER NOT NULL,
                    owner INTEGER NOT NULL,
                    source INTEGER NOT NULL,
                    label TEXT,
                    UNIQUE(bot, owner, source)
                )
            """)
            db.execute("CREATE INDEX IF NOT EXISTS open_tasks ON tasks(bot, owner, id) WHERE label IS NOT NULL")
            scope = self.bot_id, self.owner
            if done is not None:
                db.execute("UPDATE tasks SET label = NULL WHERE bot = ? AND owner = ? AND id = ?", (*scope, done))
            if add is not None:
                source, label = add
                # A completed row still remembers the incoming message ID, so a replay cannot reopen it
                existing = db.execute(
                    "SELECT id FROM tasks WHERE bot = ? AND owner = ? AND source = ?", (*scope, source)
                ).fetchone()
                if existing is None:
                    count = db.execute(
                        "SELECT count(*) FROM tasks WHERE bot = ? AND owner = ? AND label IS NOT NULL", scope
                    ).fetchone()[0]
                    if count >= MAX_OPEN:
                        raise OverflowError("Finish a task first. The list holds 20 open tasks.")
                    db.execute(
                        "INSERT INTO tasks(bot, owner, source, label) VALUES (?, ?, ?, ?)", (*scope, source, label)
                    )
            return db.execute(
                "SELECT id, label FROM tasks WHERE bot = ? AND owner = ? AND label IS NOT NULL ORDER BY id", scope
            ).fetchall()


def panel(tasks: list[tuple[int, str]]) -> tuple[str, types.ReplyInlineMarkup]:
    """Build a bounded message and give each button the database ID of its task."""
    text = [f"Open tasks ({len(tasks)})" if tasks else "All done. Add a task with /add Buy tea."]
    rows = []
    for task_id, label in tasks[:VISIBLE]:
        text.append(f"{task_id}. {label}")
        action = types.InlineButtonTypeCallback(data=f"done:{task_id}".encode("ascii"))
        button = types.KeyboardInlineButton(text=f"Done · {task_id}", type=action)
        rows.append(types.KeyboardInlineButtonRow(buttons=(button,)))
    if len(tasks) > VISIBLE:
        text.append(f"Showing the first {VISIBLE}. Use /export for the full list.")
    return "\n".join(text), types.ReplyInlineMarkup(rows=tuple(rows))


def export_text(tasks: list[tuple[int, str]]) -> bytes:
    """Produce a UTF-8 document, including a useful result for an empty list."""
    return ("".join(f"[ ] {label}\n" for _, label in tasks) or "No open tasks.\n").encode()


async def handle_button(client: Client, store: Checklist, query: types.UpdateBotCallbackQuery) -> None:
    """Answer every callback promptly. Only the owner in their private chat can close a task."""
    own_chat = isinstance(query.peer, types.PeerUser) and query.peer.user_id == query.user_id == store.owner
    match = re.fullmatch(rb"done:([1-9][0-9]{0,17})", query.data or b"") if own_chat else None
    answer = functions.MessagesSetBotCallbackAnswer(
        query_id=query.query_id, cache_time=0, message=None if match else "This button is unavailable."
    )
    await client.invoke(answer, retry=False)
    if not match:
        return
    tasks = await asyncio.to_thread(store.change, done=int(match[1]))
    text, keyboard = panel(tasks)
    try:
        await client.edit_message(
            Peer(id=store.owner, kind="user"), query.msg_id, text, reply_markup=keyboard, no_webpage=True
        )
    except RpcError as error:
        if error.rpc_error_name != "MESSAGE_NOT_MODIFIED":
            raise


async def handle(client: Client, store: Checklist, update: Update) -> None:
    """Route private messages and standard inline button presses."""
    if isinstance(update.raw, types.UpdateBotCallbackQuery):
        await handle_button(client, store, update.raw)
        return
    if not isinstance(update, NewMessage) or update.message is None:
        return
    message = update.message
    raw = message.raw
    peer = message.peer
    if (
        peer.kind != "user"
        or not isinstance(raw, types.Message | types.UpdateShortMessage)
        or raw.out
        or raw.fwd_from is not None
        or raw.via_bot_id is not None
    ):
        return
    if isinstance(raw, types.Message) and raw.from_id is not None and raw.from_id != types.PeerUser(user_id=peer.id):
        return
    if store.owner == 0:
        if message.text.strip() == "/id":
            print(f"Private /id received from Telegram user {peer.id}", flush=True)
        return
    if peer.id != store.owner:
        return
    command, _, value = message.text.strip().partition(" ")
    if command in {"/start", "/help"}:
        await client.send_message(peer, HELP)
    elif command == "/export":
        tasks = await asyncio.to_thread(store.change)
        await client.send_file(peer, export_text(tasks), file_name="checklist.txt", mime_type="text/plain")
    elif command in {"/add", "/list"}:
        label = " ".join(value.split())
        if command == "/add" and not 1 <= len(label) <= 120:
            await client.send_message(peer, "Use /add followed by 1 to 120 characters.")
            return
        try:
            tasks = await asyncio.to_thread(store.change, add=(message.id, label) if command == "/add" else None)
        except OverflowError as error:
            await client.send_message(peer, str(error))
            return
        text, keyboard = panel(tasks)
        await client.send_message(peer, text, reply_markup=keyboard if tasks else None, no_webpage=True)


async def serve(*, identify: bool) -> None:
    """Register before connecting so recovered events also go through the identity check."""
    owner = 0 if identify else int(os.environ["CHECKLIST_OWNER_ID"])
    if not identify and not 0 < owner < 2**63:
        raise ValueError("CHECKLIST_OWNER_ID must be your positive Telegram user ID")
    token = os.environ["MINIPROTO_BOT_TOKEN"]
    bot_id, separator, _ = token.partition(":")
    if not separator or not bot_id.isascii() or not bot_id.isdecimal():
        raise ValueError("Check MINIPROTO_BOT_TOKEN")
    await asyncio.to_thread(DATA.mkdir, mode=0o700, exist_ok=True)
    config = ClientConfig(
        api_id=int(os.environ["MINIPROTO_API_ID"]),
        api_hash=os.environ["MINIPROTO_API_HASH"],
        session_path=DATA / "session.sqlite",
        update_queue_overflow="wait",
    )
    client = Client(config)
    store = Checklist(DATA / "tasks.sqlite", int(bot_id), owner)
    ready = asyncio.Event()

    @client.on(Update)
    async def receive(update: Update) -> None:
        await ready.wait()
        try:
            await handle(client, store, update)
        except FloodWait as error:
            logging.warning("Telegram asked for a pause of %s seconds. Retry your command later.", error.seconds)
        except RpcError as error:
            logging.warning("Telegram request failed (%s). Use /list to check the saved state.", type(error).__name__)

    async with client:
        if not await client.is_authorized():
            await client.sign_in_bot(token)
        me = await client.get_me(refresh=True)
        if not me.is_bot or me.id != store.bot_id:
            raise RuntimeError(
                "The session belongs to a different account. Use a separate data directory for each bot."
            )
        ready.set()
        print(
            "Send /id in a private chat with your bot." if identify else "Ready. Send /start to your bot.", flush=True
        )
        await client.wait_for_updates()


def demo() -> None:
    """Exercise storage and Telegram keyboard serialization locally, without credentials or network access."""
    with tempfile.TemporaryDirectory() as folder:
        store = Checklist(Path(folder) / "tasks.sqlite", bot_id=1, owner=2)
        store.change(add=(10, "Buy tea"))
        tasks = store.change(add=(11, "Call Sam"))
        text, keyboard = panel(tasks)
        print(text)
        print(f"Inline keyboard · {len(keyboard.rows)} buttons, {len(keyboard.serialize())} wire bytes")
        tasks = store.change(done=tasks[0][0])
        print("checklist.txt")
        print(export_text(tasks).decode(), end="")


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    modes = parser.add_mutually_exclusive_group()
    modes.add_argument("--demo", action="store_true", help="run a local walkthrough without Telegram")
    modes.add_argument(
        "--identify", action="store_true", help="print the sender ID of private /id messages without replying"
    )
    args = parser.parse_args()
    if args.demo:
        demo()
    else:
        with suppress(KeyboardInterrupt):
            event_loop.run(serve(identify=args.identify))
```
