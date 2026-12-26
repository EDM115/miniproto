"""Receive high-level messages in a separate Python client with a synthetic session."""

import array
import asyncio
import json
import sys
import time
from itertools import pairwise
from pathlib import Path

import uvloop

name, port_arg, delay, duration, messages, filename = sys.argv[1:]
eager = name == "pyroblack-eager"
if eager:
    name = "pyroblack"
pause = int(delay) / 1000
seconds = int(duration)
count = int(messages)
host = "127.0.0.1"
port = int(port_arg)
key = bytes(range(256))
salt = 0x1111222233334444
clock = time.perf_counter


def saved(i):
    return 123456 if i == 5000 else i + 100


async def mini(got):
    from types import SimpleNamespace
    from typing import cast

    from tools.bench.benchmark_delivery import _DeliveryServer, _storage, session_record_from_mapping

    from miniproto import Client, ClientConfig, NewMessage

    server = _DeliveryServer(10000)
    params = SimpleNamespace(
        user=server.user, auth_key=key, server_salt=salt, endpoint=SimpleNamespace(host=host, port=port)
    )
    storage = _storage(cast(_DeliveryServer, params), 10000)
    client = Client(
        ClientConfig(
            api_id=1,
            api_hash="offline",
            session_storage=storage,
            transport=server.config,
            auto_refresh_dc_options=False,
            max_request_retries=0,
            update_queue_overflow="raise",
            request_timeout=5,
        )
    )

    @client.on(NewMessage)
    async def receive(event):
        msg = event.message
        await got(msg.id, msg.peer.id, msg.text)

    await client.connect()

    async def query(offset):
        page = await client.get_history(5000, limit=50, offset_id=offset)
        return [(m.id, m.peer.id, m.text) for m in page]

    async def close():
        saved_session = await storage.load()
        assert saved_session is not None
        snapshot = session_record_from_mapping(saved_session)
        await client.disconnect()
        assert snapshot.update_state.pts == count + 1 and snapshot.update_state.seq == count // 10 + 1

    return query, close


async def telethon(got):
    from telethon import TelegramClient, events, functions, types
    from telethon.crypto import AuthKey
    from telethon.network.connection.tcpintermediate import ConnectionTcpIntermediate
    from telethon.sessions import MemorySession

    session = MemorySession()
    session.set_dc(2, host, port)
    session.auth_key = AuthKey(key)
    session.process_entities([types.User(id=i, access_hash=saved(i), first_name="Ada") for i in range(1, 10001)])
    client = TelegramClient(
        session,
        1,
        "offline",
        connection=ConnectionTcpIntermediate,
        auto_reconnect=False,
        connection_retries=0,
        request_retries=0,
        sequential_updates=True,
    )
    client._loop = asyncio.get_running_loop()
    client._mb_entity_cache.set_self_user(10001, False, 987654)
    client._authorized = True
    client._sender._state.salt = salt
    await client._sender.connect(ConnectionTcpIntermediate(host, port, 2, loggers=client._log))
    state = await client(functions.updates.GetStateRequest())
    client._message_box.set_state(state)

    @client.on(events.NewMessage())
    async def on_message(event):
        m = event.message
        await got(m.id, m.sender_id, m.message)

    client._updates_handle = asyncio.create_task(client._update_loop())

    async def query(offset):
        page = await client.get_messages(5000, limit=50, offset_id=offset)
        return [(m.id, m.sender_id, m.message) for m in page]

    return query, client.disconnect


async def pyro(got):
    from pyrogram import Client, raw
    from pyrogram.connection.connection import Connection
    from pyrogram.connection.transport.tcp.tcp_intermediate import TCPIntermediate
    from pyrogram.session import Session
    from pyrogram.types import User

    client = Client("loopback", api_id=1, api_hash="offline", in_memory=True, workers=1)
    await client.storage.open()
    if eager:
        client.storage.CACHE_WRITE_BATCH_INTERVAL = 0
    for method, value in [
        ("dc_id", 2),
        ("api_id", 1),
        ("auth_key", key),
        ("user_id", 10001),
        ("is_bot", False),
        ("test_mode", False),
    ]:
        await getattr(client.storage, method)(value)
    await client.fetch_peers([raw.types.User(id=i, access_hash=saved(i), first_name="Ada") for i in range(1, 10001)])
    client.me = User(id=10001, first_name="Self", is_self=True, is_bot=False)
    if name == "pyroblack":
        session = Session(client, 2, key, False, server_address=host, port=port)
        connection = Connection(
            2, False, False, None, loop=client.loop, protocol_factory=TCPIntermediate, server_address=host, port=port
        )
    else:
        from pyrogram.session.session import SessionState

        session = Session(client, 2, host, port, key, False)
        connection = Connection(2, host, port, False, protocol_factory=TCPIntermediate)
        await session._set_state(SessionState.STARTED)

    # An offline test must never reconnect to a production address
    def no_reconnect(*args, **kwargs):
        raise ConnectionError("The loopback session ended")

    client.connection_factory = no_reconnect
    client.session = session
    client.is_connected = True
    session.connection = connection
    session.salt = salt
    await connection.connect()
    if name == "pyroblack":
        session.network_task = asyncio.create_task(session.network_worker())
    else:
        session.recv_task = asyncio.create_task(session.recv_worker())
    session.is_started.set()

    @client.on_message()
    async def receive(_, m):
        await got(m.id, m.from_user.id, m.text)

    await client.dispatcher.start()
    state = await session.send(raw.functions.updates.GetState(), timeout=5)
    assert state.pts == 1

    async def query(offset):
        page = [
            m
            async for m in client.get_chat_history(5000, limit=50, max_id=offset if name == "pyroblack" else offset - 1)
        ]
        return [(m.id, m.from_user.id, m.text) for m in page]

    async def close():
        await client.dispatcher.stop()
        await session.stop()
        await client.storage.close()

    return query, close


async def run():
    received = array.array("d", [0]) * count
    history = []
    wrong = []
    idx = 0

    async def got(number, sender, text):
        nonlocal idx
        if idx < count:
            received[idx] = clock()
        if (number != idx + 2 or sender != 5000 or text != f"Hello 👋 {number:08d}") and len(wrong) < 4:
            wrong.append([idx + 2, number])
        idx += 1
        if pause and idx % 10 == 0:
            await asyncio.sleep(pause)

    query, close = await {"miniproto": mini, "telethon": telethon, "pyroblack": pyro, "kurigram": pyro}[name](got)

    async def one(offset):
        a = clock()
        data = await query(offset)
        b = clock()
        assert len(data) == 50 and all(
            (n, p, t) == (expected, 5000, f"Hello 👋 {expected:08d}")
            for (n, p, t), expected in zip(data, range(offset - 1, offset - 51, -1), strict=True)
        ), data[:1]
        return a, b - a

    try:
        for _ in range(10):
            await one(51)
        print("READY", flush=True)
        start = float(sys.stdin.readline())
        for j in range(4 * seconds):
            await asyncio.sleep(max(0, start + j * 0.25 + 0.1 - clock()))
            a, elapsed = await one(101 if j % 2 else 51)
            history.append([a - start, elapsed])
        await asyncio.sleep(max(0, start + seconds + 0.04 - clock()))
        print(name, idx, "events", len(history), "pages", wrong, flush=True)
        if idx != count or wrong:
            await asyncio.to_thread(
                Path(filename + ".failed").write_text,
                json.dumps({"arrived": idx, "sent": count, "outOfOrder": wrong, "pages": len(history)}),
            )
            if name == "pyroblack" and not eager:
                # The stock writer can still have pending batches after the final sample
                await asyncio.sleep(0.25)
        assert idx == count and not wrong and all(0 < a <= b for a, b in pairwise(received))
        await asyncio.to_thread(
            Path(filename).write_text, json.dumps({"received": [t - start for t in received], "history": history})
        )
    finally:
        await close()


uvloop.run(run())
