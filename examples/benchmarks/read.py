"""Consume complete boxed updates and history pages in a single ordered stream."""

import struct
import sys
import time
from io import BytesIO

name = sys.argv[1]
pause = int(sys.argv[2]) / 1000
if name == "miniproto":
    from miniproto.tl import decode_object

    def read(b):
        obj, end = decode_object(b)
        assert end == len(b)
        return obj
elif name == "telethon":
    from telethon.extensions import BinaryReader

    def read(b):
        return BinaryReader(b).tgread_object()
else:
    from pyrogram.raw.core import TLObject

    def read(b):
        return TLObject.read(BytesIO(b))


peers = {i: 123456 if i == 5000 else i + 100 for i in range(1, 10001)}


def verify(msg, expected):
    assert msg.id == expected and msg.peer_id.user_id == 5000 and msg.message == f"Hello 👋 {expected:08d}"
    assert len(msg.entities) == 2


def run():
    counter = 1
    page = 50
    source = sys.stdin.buffer
    print(0, flush=True)
    while prefix := source.read(4):
        packet = read(source.read(struct.unpack("<I", prefix)[0]))
        assert packet.users[0].id == 5000 and packet.users[0].access_hash == peers[5000]
        if hasattr(packet, "updates"):
            assert len(packet.updates) == 10
            for u in packet.updates:
                counter += 1
                verify(u.message, counter)
                assert u.pts == counter
            if pause:
                time.sleep(pause)
            print(counter, flush=True)
        else:
            assert len(packet.messages) == 50
            for i, msg in enumerate(packet.messages):
                verify(msg, page - i)
            print(-page, flush=True)
            page = 150 - page


run()
