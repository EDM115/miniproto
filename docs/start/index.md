---
title: Start Here
description: Install miniproto, authorize a bot or user account and make your first Telegram request.
slug: /start/
generated: false
---

`miniproto` is an async-first MTProto protocol SDK for connection management, authorization, sessions, raw invocation, update state and media transfers. The planned `mpgram` package adds application-framework features. Start with a throwaway bot session, then move to a protected durable session before using a real account.

1. [Install from PyPI or prepare a source checkout](./installation.md).
2. Run the [five-minute bot quickstart](./quickstart.md) against an account and chat you control.
3. Choose [phone or bot authorization](./authentication.md) and store durable session material safely.
4. Make a [first raw call](./raw-api.md), then a [first high-level operation](./high-level-operation.md).
5. Use the small [runnable examples](./quickstart.md) as starting points rather than copying credentials into source files.

Use a separate protected session path for each account you want to retain. See [Session Security](../guides/session-security.md).
