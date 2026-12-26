---
title: "miniproto.auth.login.PhoneLogin.send_email_code"
description: "Ask Telegram to verify an email address for login."
generated: true
editUrl: false
language: "python"
kind: "function"
qualified_name: "miniproto.auth.login.PhoneLogin.send_email_code"
source_path: "src/miniproto/auth/login.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/auth/login.py#L181"
aliases: ["miniproto.PhoneLogin.send_email_code","miniproto.auth.PhoneLogin.send_email_code"]
module: "miniproto.auth.login"
---

## `miniproto.auth.login.PhoneLogin.send_email_code()`

```python
send_email_code(email: str) -> types.AccountSentEmailCode
```

Ask Telegram to verify an email address for login.

**Parameters:**

- **email** (<code>str</code>) – Address where Telegram should send the setup verification code.
