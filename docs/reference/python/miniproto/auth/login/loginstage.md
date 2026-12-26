---
title: "miniproto.auth.login.LoginStage"
description: "Public type alias `miniproto.auth.login.LoginStage`."
generated: true
editUrl: false
language: "python"
kind: "type"
qualified_name: "miniproto.auth.login.LoginStage"
source_path: "src/miniproto/auth/login.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/auth/login.py#L15"
aliases: ["miniproto.LoginStage","miniproto.auth.LoginStage"]
module: "miniproto.auth.login"
---

## `miniproto.auth.login.LoginStage`

```python
type LoginStage = Literal[
    "code", "email_setup", "email_code", "password", "sign_up", "payment", "complete", "cancelled"
]
```
