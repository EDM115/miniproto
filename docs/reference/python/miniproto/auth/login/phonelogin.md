---
title: "miniproto.auth.login.PhoneLogin"
description: "An interactive authorization started by ``Client.begin_phone_login``."
generated: true
editUrl: false
language: "python"
kind: "class"
qualified_name: "miniproto.auth.login.PhoneLogin"
source_path: "src/miniproto/auth/login.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/auth/login.py#L20"
aliases: ["miniproto.PhoneLogin","miniproto.auth.PhoneLogin"]
module: "miniproto.auth.login"
---

## `miniproto.auth.login.PhoneLogin`

```python
PhoneLogin(service: AuthService, phone: str, *, active: Callable[[], bool] | None = None, on_complete: Callable[[object], Awaitable[None]] | None = None) -> None
```

An interactive authorization started by `Client.begin_phone_login`.

Inspect `stage` after each operation. A completed login exposes `authorization` and cannot be reused. Keep this object private and in memory. It holds a phone number and a short-lived challenge. Starting another login invalidates a previous challenge on the same client.

**Attributes:**

- **stage** (<code>[LoginStage](/reference/python/miniproto/auth/login/loginstage/)</code>) – Required next input or terminal status. States are code, email_setup, email_code, password, sign_up, payment, complete and cancelled.
- **sent_code** (<code>AuthSentCode | None</code>) – Latest Telegram delivery details, including the next possible method and resend timeout.
- **authorization** (<code>AuthAuthorization | None</code>) – Completed authorization, or None until successful.
- **terms_of_service** (<code>object | None</code>) – Terms returned by Telegram for a proposed new account.
- **payment** (<code>AuthSentCodePaymentRequired | None</code>) – Payment challenge returned for supported official clients. No purchase is made.

Bind one challenge to its account and lifecycle.

**Parameters:**

- **service** (<code>[AuthService](/reference/python/miniproto/auth/service/authservice/)</code>) – Authentication methods and storage for the current client.
- **phone** (<code>str</code>) – International phone number including the country code.
- **active** (<code>Callable[[], bool] | None</code>) – Optional check that this challenge still belongs to the current session.
- **on_complete** (<code>Callable[[object], Awaitable[None]] | None</code>) – Optional hook run after the authorization has been stored.

## Public members

- [`resend()`](/reference/python/miniproto/auth/login/phonelogin/resend/) — Request the next delivery method once Telegram's resend timeout has elapsed.
- [`cancel()`](/reference/python/miniproto/auth/login/phonelogin/cancel/) — Cancel an outstanding code at Telegram and discard this local challenge
- [`submit_code()`](/reference/python/miniproto/auth/login/phonelogin/submit-code/) — Submit a login code and return the authorization or None if another stage is required.
- [`send_email_code()`](/reference/python/miniproto/auth/login/phonelogin/send-email-code/) — Ask Telegram to verify an email address for login.
- [`verify_email()`](/reference/python/miniproto/auth/login/phonelogin/verify-email/) — Verify the login email, then continue with the new stage returned by Telegram.
- [`submit_password()`](/reference/python/miniproto/auth/login/phonelogin/submit-password/) — Complete two-step verification with a fresh server challenge.
- [`sign_up()`](/reference/python/miniproto/auth/login/phonelogin/sign-up/) — Create an account when Telegram explicitly requests registration.
