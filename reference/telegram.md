# Telegram raw API

Source: https://edm115.github.io/miniproto/reference/telegram/

## Telegram API layer 238

- [Functions](https://edm115.github.io/miniproto/reference/telegram/functions.md): 911 canonical methods
- [Types](https://edm115.github.io/miniproto/reference/telegram/types.md): 1797 canonical constructors
- [RPC errors](https://edm115.github.io/miniproto/reference/telegram/errors.md): 818 pinned error records

## Provenance

- structural source: `tdlib`
- canonical schema: https://raw.githubusercontent.com/tdlib/td/48b4c4b1aaa24244f6a1795a39c9d33c2e73b06b/td/generate/scheme/telegram_api.tl
- RPC error source: https://core.telegram.org/api/errors
- prose merge precedence: TDLib → Telegram Desktop → Core JSON
- source note: TDLib telegram_api.tl and Version.h at the same revision define layer 238. Telegram Desktop layer 237 and core.telegram.org provide comparisons and documentation.

## Source-diff notes

- tdlib_vs_core: changed_count=81; core_only_count=18; overlap_count=2338; tdlib_only_count=370
- tdlib_vs_tdesktop: changed_count=3; overlap_count=2698; tdesktop_only=account.confirmSimBind, account.confirmSimBindOutbound, account.getSimBindState, account.reportSimState, account.requestSimBind, account.requestSimBindOutbound, account.simBindChallenge, null; tdlib_only=accessPointRule, help.configSimple, inputPeerPhotoFileLocationLegacy, inputStickerSetThumbLegacy, invokeWithApnsSecretPrefix, invokeWithBusinessConnectionPrefix, invokeWithGooglePlayIntegrityPrefix, invokeWithReCaptchaPrefix, ipPort, ipPortSecret
