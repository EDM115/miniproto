---
title: "STATS_MIGRATE_%d"
description: "Channel statistics for the specified channel are stored on DC %d, please re-send the query to that DC."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "303:STATS_MIGRATE_%d"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
schema_source: "tdlib"
---

# `STATS_MIGRATE_%d`

Channel statistics for the specified channel are stored on DC %d, please re-send the query to that DC.

## Error details

- code: 303
- parameterized: yes
- mapped methods: No methods are mapped.

## Python error class

```python
from miniproto.errors import StatsMigrate
```

Public access: `miniproto.errors.StatsMigrate`.

## Provenance

- structural source: `tdlib`
- RPC error source: https://core.telegram.org/api/errors
- prose merge precedence: TDLib → Telegram Desktop → Core JSON
- source note: Canonical structure is the pinned TDLib telegram_api.tl; Layer 234 comes only from the matching Telegram Desktop end-of-file marker; core.telegram.org inputs enrich documentation and RPC error metadata without overriding structure.

## Source-diff notes

- tdlib_vs_core: changed_count=77; core_only_count=18; overlap_count=2338; tdlib_only_count=307
- tdlib_vs_tdesktop: changed_count=0; overlap_count=2634; tdesktop_only=null; tdlib_only=accessPointRule, bots.setBotSettings, help.configSimple, inputPeerPhotoFileLocationLegacy, inputStickerSetThumbLegacy, invokeWithApnsSecretPrefix, invokeWithBusinessConnectionPrefix, invokeWithGooglePlayIntegrityPrefix, invokeWithReCaptchaPrefix, ipPort, ipPortSecret
