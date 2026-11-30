---
title: "PHONE_CODE_EMPTY"
description: "phone_code is missing."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:PHONE_CODE_EMPTY"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
schema_source: "tdlib"
---

# `PHONE_CODE_EMPTY`

phone_code is missing.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`account.changePhone`](/reference/telegram/functions/account/change-phone/), [`account.confirmPhone`](/reference/telegram/functions/account/confirm-phone/), [`account.sendVerifyEmailCode`](/reference/telegram/functions/account/send-verify-email-code/), [`account.verifyPhone`](/reference/telegram/functions/account/verify-phone/), [`auth.requestFirebaseSms`](/reference/telegram/functions/auth/request-firebase-sms/), [`auth.resendCode`](/reference/telegram/functions/auth/resend-code/), [`auth.signIn`](/reference/telegram/functions/auth/sign-in/), [`auth.signUp`](/reference/telegram/functions/auth/sign-up/)

## Python error class

```python
from miniproto.errors import PhoneCodeEmpty
```

Public access: `miniproto.errors.PhoneCodeEmpty`.

## Provenance

- structural source: `tdlib`
- RPC error source: https://core.telegram.org/api/errors
- prose merge precedence: TDLib → Telegram Desktop → Core JSON
- source note: Canonical structure is the pinned TDLib telegram_api.tl; Layer 234 comes only from the matching Telegram Desktop end-of-file marker; core.telegram.org inputs enrich documentation and RPC error metadata without overriding structure.

## Source-diff notes

- tdlib_vs_core: changed_count=77; core_only_count=18; overlap_count=2338; tdlib_only_count=307
- tdlib_vs_tdesktop: changed_count=0; overlap_count=2634; tdesktop_only=null; tdlib_only=accessPointRule, bots.setBotSettings, help.configSimple, inputPeerPhotoFileLocationLegacy, inputStickerSetThumbLegacy, invokeWithApnsSecretPrefix, invokeWithBusinessConnectionPrefix, invokeWithGooglePlayIntegrityPrefix, invokeWithReCaptchaPrefix, ipPort, ipPortSecret
