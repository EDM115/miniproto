"""Exercise the tutorial with generated requests, simulated Telegram replies and a real task database."""

from __future__ import annotations

import asyncio
import re
import runpy
from dataclasses import replace
from pathlib import Path
from typing import Any, cast

import pytest
from examples.checklist_bot import MAX_OPEN, VISIBLE, Checklist, export_text, handle, panel

from miniproto import (
    AuthKey,
    Client,
    ClientConfig,
    DCOption,
    InMemorySessionStorage,
    NewMessage,
    Peer,
    SessionRecord,
    Update,
    UserIdentity,
)
from miniproto.invoke import RawSender, _innermost_request
from miniproto.messages import message_from_raw
from miniproto.raw import functions, types
from miniproto.raw.base import TLRequest


def test_tutorial_exercises_run_offline_as_standalone_scripts(tmp_path: Path, monkeypatch: pytest.MonkeyPatch) -> None:
    root = Path(__file__).resolve().parents[2]
    monkeypatch.syspath_prepend(str(root / "examples"))
    monkeypatch.chdir(tmp_path)
    exercised = []
    for page in sorted((root / "docs" / "tutorial").glob("*.md")):
        for name, body in re.findall(
            r'^```python title="(try_\w+\.py)"\n(.*?)^```', page.read_text(encoding="utf-8"), flags=re.M | re.S
        ):
            script = tmp_path / name
            script.write_text(body, encoding="utf-8")
            runpy.run_path(str(script), run_name="__main__")
            exercised.append(script)
    assert exercised


class _BotPeer:
    is_connected = True
    connection_initialized = True

    def __init__(self) -> None:
        self.requests: list[Any] = []

    async def request(self, wrapped: object, **kwargs: object) -> object:
        request = _innermost_request(wrapped)
        assert isinstance(request, TLRequest)
        # Encode/decode the lesson's actual nested markup and file requests
        assert type(request).deserialize(request.serialize()) == request
        self.requests.append(request)
        if isinstance(request, functions.MessagesSetBotCallbackAnswer | functions.UploadSaveFilePart):
            return types.BoolTrue()
        if isinstance(request, functions.MessagesEditMessage):
            return types.Updates(updates=(), users=(), chats=(), date=100, seq=0)
        if isinstance(request, functions.MessagesSendMedia | functions.MessagesSendMessage):
            return types.UpdateShortSentMessage(id=200, pts=1, pts_count=1, date=100)
        raise AssertionError(type(request).__name__)

    async def disconnect(self) -> None:
        self.is_connected = False


def _bot() -> tuple[Client, _BotPeer]:
    sender = _BotPeer()
    session = SessionRecord(
        dc_id=2,
        dc_options=(DCOption(id=2, ip_address="127.0.0.1", port=443),),
        user=UserIdentity(id=55, is_bot=True),
        auth_key=AuthKey(dc_id=2, key=b"b" * 256),
    )
    client = Client(
        ClientConfig(api_id=1, api_hash="synthetic", session_storage=InMemorySessionStorage(session)),
        _updates_enabled=False,
    )
    client._sender = cast(RawSender, sender)
    return client, sender


def _command(text: str, message_id: int = 1, user: int = 21, **kwargs: Any) -> NewMessage:
    raw = types.Message(id=message_id, date=100, peer_id=types.PeerUser(user_id=user), message=text, **kwargs)
    return NewMessage(raw=raw, message=message_from_raw(raw, fallback_peer=Peer(id=user, kind="user")))


def _click(data: bytes, *, user: int = 21, peer: object | None = None) -> Update:
    return Update(
        raw=types.UpdateBotCallbackQuery(
            query_id=42, user_id=user, peer=peer or types.PeerUser(user_id=user), msg_id=200, chat_instance=1, data=data
        )
    )


def test_bot_round_trip_replays_and_restart(tmp_path: Path) -> None:
    store = Checklist(tmp_path / "list.sqlite", 55, 21)

    async def run() -> None:
        client, sender = _bot()
        async with client:
            await handle(client, store, _command("/add Buy tea"))
            button = sender.requests[-1].reply_markup.rows[0].buttons[0]
            assert button.type.data == b"done:1"
            await handle(client, store, _command("/add Call Sam 🌿", message_id=2))
            await handle(client, store, _command("/add Buy tea"))
            await handle(client, store, _click(button.type.data))
            ack, edit = sender.requests[-2:]
            assert isinstance(ack, functions.MessagesSetBotCallbackAnswer)
            assert (ack.query_id, ack.cache_time, ack.message) == (42, 0, None)
            assert isinstance(edit, functions.MessagesEditMessage)
            assert edit.id == 200 and edit.peer.user_id == 21
            assert edit.reply_markup.rows[0].buttons[0].type.data == b"done:2"
            await handle(client, store, _click(button.type.data))
            await handle(client, store, _command("/add Buy tea"))
        reopened = Checklist(store.path, store.bot_id, store.owner)
        second, new_sender = _bot()
        async with second:
            await handle(second, reopened, _command("/export", message_id=4))
            part, send = new_sender.requests
            assert isinstance(part, functions.UploadSaveFilePart)
            assert part.bytes.decode() == "[ ] Call Sam 🌿\n"
            assert isinstance(send, functions.MessagesSendMedia)
            assert send.media.file.name == "checklist.txt"
            await handle(second, reopened, _click(b"done:2"))
            assert not new_sender.requests[-1].reply_markup.rows

    asyncio.run(run())
    assert store.change() == []


@pytest.mark.parametrize(
    "event",
    [
        _command("/add from a stranger", user=22),
        _command("/add outgoing", out=True),
        _command("/add forwarded", fwd_from=types.MessageFwdHeader(date=100)),
        _command("/add bot", via_bot_id=99),
        _command("/add mismatched sender", from_id=types.PeerUser(user_id=99)),
        _click(b"done:1", user=99),
        _click(b"done:1", peer=types.PeerChat(chat_id=21)),
        _click(b"done:1", peer=types.PeerUser(user_id=22)),
        _click(b"done:1\n"),
        _click(b"done:" + b"1" * 60),
        _click(b"done:\xff"),
    ],
)
def test_bot_ignores_unauthorized_input_and_answers_invalid_callbacks(tmp_path: Path, event: Update) -> None:
    store = Checklist(tmp_path / "list.sqlite", 55, 21)
    before = store.change(add=(1, "retained"))

    async def run() -> None:
        client, sender = _bot()
        async with client:
            await handle(client, store, event)
            if isinstance(event.raw, types.UpdateBotCallbackQuery):
                (answer,) = sender.requests
                assert isinstance(answer, functions.MessagesSetBotCallbackAnswer)
                assert answer.query_id == 42 and answer.message
            else:
                assert not sender.requests

    asyncio.run(run())
    assert store.change() == before


def test_bot_bounds_the_panel_and_isolates_each_account(tmp_path: Path) -> None:
    store = Checklist(tmp_path / "tasks.sqlite", 55, 21)
    for index in range(MAX_OPEN):
        store.change(add=(index + 1, "🌳" * 120))
    with pytest.raises(OverflowError):
        store.change(add=(MAX_OPEN + 1, "full"))
    text, keyboard = panel(store.change())
    assert len(keyboard.rows) == VISIBLE
    assert len(text.encode("utf-16-le")) // 2 < 4096
    assert len(export_text(store.change()).splitlines()) == MAX_OPEN
    for other in (replace(store, owner=22), replace(store, bot_id=56)):
        assert other.change(done=1) == []
    assert len(store.change(done=1)) == MAX_OPEN - 1
    assert len(store.change(add=(MAX_OPEN + 1, "room again"))) == MAX_OPEN
