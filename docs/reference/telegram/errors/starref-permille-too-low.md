---
title: "STARREF_PERMILLE_TOO_LOW"
description: "The specified commission_permille is too low: the minimum and maximum values for this parameter are contained in the [starref_min_commission_permille](https://core.telegram.org/api/config#starref-min-commission-permille) and [starref_max_commission_permille](https://core.telegram.org/api/config#starref-max-commission-permille) client configuration parameters."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:STARREF_PERMILLE_TOO_LOW"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The specified commission_permille is too low: the minimum and maximum values for this parameter are contained in the [starref_min_commission_permille](https://core.telegram.org/api/config#starref-min-commission-permille) and [starref_max_commission_permille](https://core.telegram.org/api/config#starref-max-commission-permille) client configuration parameters.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`bots.updateStarRefProgram()`](/reference/telegram/functions/bots/update-star-ref-program/)

## Python error class

```python
from miniproto.errors import StarrefPermilleTooLow
```

Public access: `miniproto.errors.StarrefPermilleTooLow`.

[Schema sources](/reference/telegram/#provenance)
