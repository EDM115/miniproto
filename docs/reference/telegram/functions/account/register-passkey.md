---
title: "account.registerPasskey"
description: "No description provided by the pinned schema."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "account.registerPasskey"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "account"
schema_source: "tdlib"
constructor_id: "0x55b41fd6"
---

# `account.registerPasskey`

No description provided by the pinned schema.

## Signature

```tl
account.registerPasskey#55b41fd6 credential:InputPasskeyCredential = Passkey;
```

## Result type

`Passkey`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| credential | InputPasskeyCredential | — | — | No description provided by the pinned schema. |

## Python binding

```python
from miniproto.raw.functions import AccountRegisterPasskey
```

Public access: `miniproto.raw.functions.AccountRegisterPasskey`.

## Class reference

```python
from miniproto.raw.functions import AccountRegisterPasskey

# Refer to the raw request class without constructing it or calling Telegram
request_type = AccountRegisterPasskey
```

## Result family

[`Passkey`](/reference/telegram/types/results/passkey/)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](/reference/telegram/errors/business-connection-not-allowed/) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`CREDENTIAL_INVALID`](/reference/telegram/errors/credential-invalid/) | The specified credential is invalid. |
| 400 | [`PASSKEY_ORIGIN_MISMATCH`](/reference/telegram/errors/passkey-origin-mismatch/) | Third-party clients currently don't support passkeys even when changing the origin. |
| 401 | [`AUTH_KEY_UNREGISTERED`](/reference/telegram/errors/auth-key-unregistered/) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

[`InputPasskeyCredential`](/reference/telegram/types/results/input-passkey-credential/)
Known selected constructors: [`inputPasskeyCredentialPublicKey`](/reference/telegram/types/base/input-passkey-credential-public-key/)

## Returned types

[`Passkey`](/reference/telegram/types/results/passkey/)
Known selected constructors: [`passkey`](/reference/telegram/types/base/passkey/)

## Related methods

[`auth.finishPasskeyLogin`](/reference/telegram/functions/auth/finish-passkey-login/)

## Availability evidence

- user only

## Provenance

- structural source: `tdlib`
- canonical schema: https://raw.githubusercontent.com/tdlib/td/refs/heads/master/td/generate/scheme/telegram_api.tl
- prose merge precedence: TDLib → Telegram Desktop → Core JSON
- source note: Canonical structure is the pinned TDLib telegram_api.tl; Layer 234 comes only from the matching Telegram Desktop end-of-file marker; core.telegram.org inputs enrich documentation and RPC error metadata without overriding structure.

## Source-diff notes

- tdlib_vs_core: changed_count=77; core_only_count=18; overlap_count=2338; tdlib_only_count=307
- tdlib_vs_tdesktop: changed_count=0; overlap_count=2634; tdesktop_only=null; tdlib_only=accessPointRule, bots.setBotSettings, help.configSimple, inputPeerPhotoFileLocationLegacy, inputStickerSetThumbLegacy, invokeWithApnsSecretPrefix, invokeWithBusinessConnectionPrefix, invokeWithGooglePlayIntegrityPrefix, invokeWithReCaptchaPrefix, ipPort, ipPortSecret
