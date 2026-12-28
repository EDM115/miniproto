# Bot, phone and QR login

Source: https://edm115.github.io/miniproto/start/authentication/

Choose one [encrypted session path](https://edm115.github.io/miniproto/guides/session-security.md) per account and environment. Set `MINIPROTO_SESSION_KEY` before constructing the client. Keep this key in a secret manager. A bot token, phone code, two-step password and QR login URL are also secrets.

## Choose a login

| Account or flow                  | Call                                                                                  | Best fit                                                                                |
| -------------------------------- | ------------------------------------------------------------------------------------- | --------------------------------------------------------------------------------------- |
| Bot                              | [sign_in_bot](https://edm115.github.io/miniproto/reference/python/miniproto/client/client/sign-in-bot.md)             | A token from [@BotFather](https://t.me/BotFather)                                       |
| User with a code                 | [sign_in_phone](https://edm115.github.io/miniproto/reference/python/miniproto/client/client/sign-in-phone.md)         | A command-line tool that can prompt for a code and password                             |
| User with a multi-step challenge | [begin_phone_login](https://edm115.github.io/miniproto/reference/python/miniproto/client/client/begin-phone-login.md) | An interface that needs to display delivery options, handle email or offer cancellation |
| User with a signed-in device     | [sign_in_qr](https://edm115.github.io/miniproto/reference/python/miniproto/client/client/sign-in-qr.md)               | A local interface that renders rotating QR codes                                        |

For a throwaway bot, start with the [quickstart](https://edm115.github.io/miniproto/start/quickstart.md). To keep the same bot login across restarts, follow the [checklist connection lesson](https://edm115.github.io/miniproto/tutorial/connect.md).

## Sign in an existing user

Set `MINIPROTO_API_ID`, `MINIPROTO_API_HASH`, `MINIPROTO_PHONE` with the international number, and the session key. Use a private terminal that supports hidden input. Save this as `login.py` and run `uv run python login.py`.

```python title="login.py"
import asyncio
import getpass
import os
import warnings

from miniproto import Client, ClientConfig, event_loop


async def prompt(label: str) -> str:
    with warnings.catch_warnings():
        warnings.simplefilter("error", getpass.GetPassWarning)
        return await asyncio.to_thread(getpass.getpass, label)


async def main() -> None:
    config = ClientConfig(
        api_id=int(os.environ["MINIPROTO_API_ID"]),
        api_hash=os.environ["MINIPROTO_API_HASH"],
        session_path="personal.session.sqlite",
    )
    async with Client(config) as client:
        if not await client.is_authorized():
            await client.sign_in_phone(
                os.environ["MINIPROTO_PHONE"],
                code_callback=lambda: prompt("Telegram code: "),
                password_callback=lambda: prompt("Two-step password: "),
            )
        me = await client.get_me(refresh=True)
        if me.is_bot:
            raise RuntimeError("Choose a user session")
        print("User session ready")


if __name__ == "__main__":
    event_loop.run(main())
```

Keep codes as strings so leading zeroes survive. Telegram decides where to deliver them. The program prompts only when required. An invalid code raises `InvalidCode`. If a password is required and you provided no callback, expect `PasswordRequired`. A callback login that reaches registration raises `SignUpRequired`. It never silently registers a new account.  
The local `is_authorized()` check looks for an authorization key paired with an identity or a validated imported login. A key alone can exist before sign-in. A local check cannot detect a server-side revocation. `get_me(refresh=True)` requests a refreshed identity and may preserve the cached one if Telegram returns no concrete user.

## Can I sign in with a passkey?

Telegram [restricts passkey login in unofficial apps](https://core.telegram.org/api/passkeys#passkeys-in-unofficial-telegram-apps). The raw passkey declarations appear in the layer reference because Telegram ships them in its schema. Use the phone or QR flow for a user account.

## Handle the challenge one step at a time

For a richer interface, replace the call to `sign_in_phone()` with `await complete_login(client)` from the function below. It uses `Client`, `os` and `prompt` from the previous program. Define it before running `main`.

```python
async def complete_login(client: Client) -> None:
    login = await client.begin_phone_login(os.environ["MINIPROTO_PHONE"])
    while login.stage != "complete":
        match login.stage:
            case "email_setup":
                await login.send_email_code(await prompt("Login email: "))
            case "email_code":
                await login.verify_email(await prompt("Email setup code: "))
            case "code":
                await login.submit_code(await prompt("Login code: "))
            case "password":
                await login.submit_password(await prompt("Two-step password: "))
            case "sign_up" | "payment":
                stage = login.stage
                await login.cancel()
                raise RuntimeError(f"This example stops at {stage}")
            case _:
                raise RuntimeError("Login stopped")
```

[PhoneLogin](https://edm115.github.io/miniproto/reference/python/miniproto/auth/login/phonelogin.md) has one active stage. Reinspect it after every operation. Saved future tokens can complete login or move directly to a password challenge. Email setup and an ordinary login code delivered by email are separate steps. When a different delivery method is available, respect the timeout in `login.sent_code` before calling `await login.resend()`. Use `await login.cancel()` to abandon an active challenge. A new login attempt or disconnect invalidates the old one.  
The library exposes `sign_up()` for an explicit registration flow with informed agreement to any returned terms. The example stops before creating an account or purchasing anything. See [Telegram's authorization flow](https://core.telegram.org/api/auth) for platform-specific options.

## Approve a QR code

If you already have a trusted Telegram session, use [QR login](https://core.telegram.org/api/qr-login). Give the library a function that displays a QR code on the local screen. It receives a private `tg://login` URL and an absolute Unix expiry. Replace the old code on every call. Clear it on success, cancellation or timeout. This function plugs into the same program and uses its password prompt.

```python
from collections.abc import Callable


async def approve_on_device(
    client: Client, show_private_qr: Callable[[str, int], None], clear_qr: Callable[[], None]
) -> None:
    try:
        await client.sign_in_qr(show_private_qr, password_callback=lambda: prompt("Two-step password: "), timeout=120)
    finally:
        clear_qr()
```

The callback renders the image in your own interface. Never send the URL to a remote QR generator or include it in a log. The helper handles token rotation, approval updates and DC migration. Keep updates enabled for the entire login.

## Disconnect or log out

A normal context exit disconnects, closes storage and preserves the login on disk. Create a fresh client with the same path and key for a later run. `await client.log_out()` intentionally ends this Telegram authorization. The client drops the old account's state and can retain future authentication tokens returned by Telegram. Keep the remaining database protected.  
For import, disconnect first and use a new client with empty storage. Read [portable session strings](https://edm115.github.io/miniproto/guides/session-security.md#portable-session-strings) before replacing any existing state.  
Next, [make your first high-level call](https://edm115.github.io/miniproto/start/high-level-operation.md).
