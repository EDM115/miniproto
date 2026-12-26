---
title: "miniproto.auth.login.PhoneLogin.submit_password"
description: "Complete two-step verification with a fresh server challenge."
generated: true
editUrl: false
language: "python"
kind: "function"
qualified_name: "miniproto.auth.login.PhoneLogin.submit_password"
source_path: "src/miniproto/auth/login.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/auth/login.py#L229"
aliases: ["miniproto.PhoneLogin.submit_password","miniproto.auth.PhoneLogin.submit_password"]
module: "miniproto.auth.login"
---

## `miniproto.auth.login.PhoneLogin.submit_password()`

```python
submit_password(password: str) -> types.AuthAuthorization
```

Complete two-step verification with a fresh server challenge.

**Parameters:**

- **password** (<code>str</code>) – Telegram two-step verification password, never written to session storage.
