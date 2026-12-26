---
title: "BUSINESS_WORK_HOURS_PERIOD_INVALID"
description: "The specified work hours are invalid, see [here &raquo;](https://core.telegram.org/api/business#opening-hours) for the exact requirements."
generated: true
editUrl: false
language: "telegram"
kind: "error"
qualified_name: "400:BUSINESS_WORK_HOURS_PERIOD_INVALID"
source_path: "tools/schema/rpc-errors.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/rpc-errors.json"
namespace: "errors"
layer: 238
schema_source: "tdlib"
---

The specified work hours are invalid, see [here &raquo;](https://core.telegram.org/api/business#opening-hours) for the exact requirements.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`account.updateBusinessWorkHours()`](/reference/telegram/functions/account/update-business-work-hours/)

## Python error class

```python
from miniproto.errors import BusinessWorkHoursPeriodInvalid
```

Public access: `miniproto.errors.BusinessWorkHoursPeriodInvalid`.

[Schema sources](/reference/telegram/#provenance)
