import asyncio


async def carry(r, w):
    q = asyncio.Queue(256)

    async def deliver():
        while True:
            t, b = await q.get()
            if not b:
                return
            await asyncio.sleep(max(0, t + 0.025 - asyncio.get_running_loop().time()))
            w.write(b)
            if w.transport.get_write_buffer_size() > 2097152:
                await w.drain()

    sender = asyncio.create_task(deliver())
    try:
        while True:
            buf = await r.read(128 * 1024)
            await q.put((asyncio.get_running_loop().time(), buf))
            if not buf:
                break
        await sender
    except (ConnectionError, asyncio.CancelledError):
        pass
    finally:
        sender.cancel()
        w.close()


async def tunnel(a, b, port):
    r, w = await asyncio.open_connection("127.0.0.1", port)
    await asyncio.gather(carry(a, w), carry(r, b))
