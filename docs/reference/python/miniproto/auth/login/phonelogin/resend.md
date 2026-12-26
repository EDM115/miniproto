---
title: "miniproto.auth.login.PhoneLogin.resend"
description: "Request the next delivery method once Telegram's resend timeout has elapsed."
generated: true
editUrl: false
language: "python"
kind: "function"
qualified_name: "miniproto.auth.login.PhoneLogin.resend"
source_path: "src/miniproto/auth/login.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/auth/login.py#L136"
aliases: ["miniproto.PhoneLogin.resend","miniproto.auth.PhoneLogin.resend"]
module: "miniproto.auth.login"
---

## `miniproto.auth.login.PhoneLogin.resend()`

```python
resend(*, reason: str | None = None) -> types.AuthAuthorization | None
```

Request the next delivery method once Telegram's resend timeout has elapsed.

**Parameters:**

- **reason** (<code>str | None</code>) – Optional reason the previous delivery method could not be used.
