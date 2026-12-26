---
title: "miniproto.auth.login.PhoneLogin.submit_code"
description: "Submit a login code and return the authorization or None if another stage is required."
generated: true
editUrl: false
language: "python"
kind: "function"
qualified_name: "miniproto.auth.login.PhoneLogin.submit_code"
source_path: "src/miniproto/auth/login.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/auth/login.py#L160"
aliases: ["miniproto.PhoneLogin.submit_code","miniproto.auth.PhoneLogin.submit_code"]
module: "miniproto.auth.login"
---

## `miniproto.auth.login.PhoneLogin.submit_code()`

```python
submit_code(code: str) -> types.AuthAuthorization | None
```

Submit a login code and return the authorization or None if another stage is required.

**Parameters:**

- **code** (<code>str</code>) – Code from Telegram, the login email, SMS or call, including any leading zeroes.
