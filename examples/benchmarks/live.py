"""Measure public, pre-login Telegram calls. No account session or profile is read."""

import asyncio
import json
import os
import sys
import time
from datetime import UTC, datetime

from miniproto import Client, ClientConfig, InMemorySessionStorage
from miniproto.auth.bootstrap import ensure_auth_key
from miniproto.config import TransportConfig
from miniproto.raw import functions, types


async def run():
    storage = InMemorySessionStorage()
    config = ClientConfig(
        api_id=int(os.environ["MINIPROTO_API_ID"]),
        api_hash=os.environ["MINIPROTO_API_HASH"],
        session_storage=storage,
        dc_id=2,
        transport=TransportConfig(mode="tcp_intermediate"),
        auto_refresh_dc_options=False,
        request_timeout=15,
        max_request_retries=0,
        flood_sleep_threshold=0,
    )
    measurements: dict[str, list[float]] = {"nearest": [], "config": []}
    samples = {"date": datetime.now(UTC).date().isoformat(), "dc": config.dc_id, **measurements}
    client = Client(config)
    try:
        start = time.perf_counter()
        await ensure_auth_key(config, storage)
        await client.connect()
        cold = await client.invoke(functions.HelpGetConfig())
        samples["first"] = round((time.perf_counter() - start) * 1000, 3)
        if not isinstance(cold, types.Config) or cold.test_mode or cold.this_dc != config.dc_id:
            raise RuntimeError("Unexpected data center")
        for _ in range(11):
            for label, request, kind in [
                ("nearest", functions.HelpGetNearestDc(), types.NearestDc),
                ("config", functions.HelpGetConfig(), types.Config),
            ]:
                await asyncio.sleep(1.5)
                start = time.perf_counter()
                response = await client.invoke(request)
                elapsed = time.perf_counter() - start
                if not isinstance(response, kind) or response.this_dc != config.dc_id:
                    raise RuntimeError("Unexpected response")
                measurements[label].append(round(elapsed * 1000, 3))
    finally:
        await client.disconnect()
    print(json.dumps(samples))


if __name__ == "__main__":
    if sys.argv[1:] != ["--live"]:
        raise SystemExit(
            "Pass --live to make 23 public requests to Telegram. Set MINIPROTO_API_ID and MINIPROTO_API_HASH first."
        )
    try:
        asyncio.run(run())
    except Exception as exc:
        raise SystemExit(
            f"Stopped on {type(exc).__name__}. Check your network and app settings. Respect any Telegram flood wait."
        ) from None
