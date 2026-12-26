---
title: "2. Connect your bot"
description: "Get application credentials, sign in a dedicated bot, protect its session and allow one private Telegram user."
slug: /tutorial/connect/
generated: false
---

Use a new private test bot for this lesson. Stop any other process that receives updates for it, including an old Bot API poller. You'll start the bot twice, first to identify yourself and then to accept commands.

## Three credentials and a local key

1. Open [Telegram's API development tools](https://my.telegram.org/apps) with your own account. Create or select your application. Save its numeric `api_id` and its `api_hash`.
2. Open the verified [@BotFather](https://t.me/BotFather) conversation in Telegram and use `/newbot`. Pick a name and a username. Store the token privately.
3. Generate a random secret in your password manager and keep it for this installation. The same key opens the encrypted session after a restart. Choose at least 32 random bytes, encoded as text.  

The application credentials identify the software. The token authorizes the bot. Your local key protects the Telegram session stored on disk. A bot token alone is enough for some HTTP Bot API clients. This program connects through [MTProto](../concepts/mtproto-and-bot-api.md), so it needs the application credentials too.

## Keep secrets out of the program

Supply the following variables through a private process environment. For local development with uv, create a file named `.env` beside the bot and put `.env` and `.checklist/` in `.gitignore` **before** filling it in. On macOS or Linux, restrict access with `chmod 600 .env`. On Windows, limit access to your user in the file's Security settings. Replace each value in the editor.

```dotenv
MINIPROTO_API_ID=replace_with_your_number
MINIPROTO_API_HASH=replace_with_your_application_hash
MINIPROTO_BOT_TOKEN=replace_with_your_private_bot_token
MINIPROTO_SESSION_KEY=replace_with_your_saved_random_key
```

The example reads the process environment. `uv run --env-file .env` loads the file for that command. If you already supply these variables through a secret manager, omit `--env-file .env` throughout. Keep the key separately from any backups of the session.

## Identify your account

```sh
uv run --env-file .env python checklist_bot.py --identify
```

Wait for the prompt, open **your new bot** in Telegram, tap **Start**, then send `/id` in a private conversation. Only the terminal prints the sender's numeric ID. No reply appears in Telegram. Match it to the request you just sent, then press Ctrl+C. This mode reports anyone who sends a private `/id`. Avoid leaving it running or selecting an unexpected ID.  
Add your own ID as a fifth line in the private file. The number here is illustrative.

```dotenv
CHECKLIST_OWNER_ID=123456789
```

Do not use the leading digits from the bot token here. Those belong to the bot.

## Start the bot

```sh
uv run --env-file .env python checklist_bot.py
```

Wait for `Ready`, then send `/start`. You should get the short command list. Send `/add Buy tea` and check for the button. Stop and restart the program in the same folder, then send `/list`. Your task should still be there.

## What happened on the first run?

`serve()` builds a [ClientConfig](../reference/python/miniproto/config/clientconfig.md) and registers the handler before connecting. Inside `async with client` it asks `is_authorized()` about stored state, calls `sign_in_bot()` when needed and requests the current identity with `get_me(refresh=True)`. It checks both the account type and the numeric bot ID before opening the handler's gate.  
The bot creates `.checklist/session.sqlite` for its encrypted login and `.checklist/tasks.sqlite` for your list. Give every bot its own directory. If you change bot tokens and see a different-account error, stop the program and select the correct directory. Never overwrite an existing login to silence that warning.  
Next, [follow a command through the handler](./commands.md).
