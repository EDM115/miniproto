---
title: "miniproto.auth.service.AuthService.begin_phone_login"
description: "Begin a login with saved future tokens, letting Telegram choose the next challenge."
generated: true
editUrl: false
language: "python"
kind: "function"
qualified_name: "miniproto.auth.service.AuthService.begin_phone_login"
source_path: "src/miniproto/auth/service.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/auth/service.py#L90"
aliases: ["miniproto.AuthService.begin_phone_login","miniproto.auth.AuthService.begin_phone_login"]
module: "miniproto.auth.service"
---

## `miniproto.auth.service.AuthService.begin_phone_login()`

```python
begin_phone_login(phone: str, *, active: Callable[[], bool] | None = None, on_complete: Callable[[object], Awaitable[None]] | None = None) -> PhoneLogin
```

Begin a login with saved future tokens, letting Telegram choose the next challenge.

**Parameters:**

- **phone** (<code>str</code>) – Phone number with international country code.
- **active** (<code>Callable[[], bool] | None</code>) – Optional guard against a superseded login.
- **on_complete** (<code>Callable[[object], Awaitable[None]] | None</code>) – Optional callback receiving the stored Telegram authorization.
