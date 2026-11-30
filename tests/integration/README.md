# Integration Tests

Enable live tests with `MINIPROTO_INTEGRATION=1`. Set `MINIPROTO_TEST_PHONE` to a reserved test account and configure the endpoint for `MINIPROTO_TEST_DC_ID` to run the test-DC sign-in and identity check. Telegram documents the fixed code for these accounts. Use `MINIPROTO_TEST_PASSWORD` if the test account has 2FA. [Telegram test accounts](https://core.telegram.org/api/auth#test-accounts)  
Production tests additionally require `MINIPROTO_REAL_INTEGRATION=1`. Bot auth takes `MINIPROTO_BOT_TOKEN`. Phone auth uses `MINIPROTO_REAL_PHONE` and prompts for the current one-time code when `MINIPROTO_LIVE_PROMPT_CODE=1` and pytest runs interactively. Encrypted production sessions persist under `.tmp/` using `MINIPROTO_SESSION_KEY`. Keep credentials in the ignored `.env` or CI secrets and enter production login codes at the prompt.  

Run the selected smoke checks locally:

```pwsh
uv run pytest tests/integration/test_auth_live.py tests/integration/test_messages_live.py tests/integration/test_media_live.py
```

The production checks cover bot authorization plus `get_me()`, phone authorization plus `get_me()` and reconnect from persisted session, Saved Messages send plus `messages.getHistory` and Saved Messages file upload plus download byte comparison.

The media-limit benchmark runs outside pytest. It uploads and downloads Telegram's default 2,097,152,000-byte (2000 MiB) payload unless you override its size or part limit. Both integration gates and authorized accounts are required.

```pwsh
$env:MINIPROTO_INTEGRATION = "1"
$env:MINIPROTO_REAL_INTEGRATION = "1"
$env:MINIPROTO_LIVE_BENCH = "1"
$env:MINIPROTO_LIVE_BENCH_DC_ID = "4"
uv run poe bench-live-media --actor both
```

This runs user and bot transfers against DC 4. User uploads target Saved Messages; bot uploads require `MINIPROTO_LIVE_BENCH_BOT_PEER`. For download-only runs, provide a file ID. The [development guide](../../docs/project/development.md#live-media-limit-benchmark) documents the other options.

The manual `.github/workflows/live-media-bench.yml` workflow runs smoke or matrix mode on Linux or Windows. Matrix smoke has four cells; full mode has 576. The workflow restores optional encrypted sessions from secrets and can provision string sessions when an actor's session path is absent. Provisioning checks the requested DC and account kind, then skips existing files. The workflow uploads logs and JSON artifacts even when a run fails. The development guide covers session preparation and matrix controls.
