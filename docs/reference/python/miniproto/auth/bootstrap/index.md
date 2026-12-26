---
title: "miniproto.auth.bootstrap"
description: "Bootstrap and persist the MTProto authorization key for a session."
generated: true
editUrl: false
language: "python"
kind: "module"
qualified_name: "miniproto.auth.bootstrap"
source_path: "src/miniproto/auth/bootstrap.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/auth/bootstrap.py"
module: "miniproto.auth.bootstrap"
---

## `miniproto.auth.bootstrap`

Bootstrap and persist the MTProto authorization key for a session.

## Classes

- [`UnencryptedAuthKeyTransport`](./unencryptedauthkeytransport/) — Exchange unencrypted MTProto authorization packets over one transport.

## Functions

- [`ensure_auth_key()`](./ensure-auth-key/) — Preserve an existing MTProto key or create and store one with DC options.
- [`telegram_rsa_public_keys()`](./telegram-rsa-public-keys/) — Return Telegram's trusted RSA public keys for the selected environment.
