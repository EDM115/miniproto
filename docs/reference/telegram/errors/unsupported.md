---
title: "UNSUPPORTED"
description: "`require_payment` cannot be *set* by users, only by monoforums: users must instead use the [inputPrivacyKeyNoPaidMessages](https://core.telegram.org/constructor/inputPrivacyKeyNoPaidMessages) privacy setting to remove a previously added exemption."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:UNSUPPORTED"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

`require_payment` cannot be *set* by users, only by monoforums: users must instead use the [inputPrivacyKeyNoPaidMessages](https://core.telegram.org/constructor/inputPrivacyKeyNoPaidMessages) privacy setting to remove a previously added exemption.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`account.toggleNoPaidMessagesException()`](/reference/telegram/functions/account/toggle-no-paid-messages-exception/)

## Python error class

```python
from miniproto.errors import Unsupported
```

Public access: `miniproto.errors.Unsupported`.

[Schema sources](/reference/telegram/#provenance)
