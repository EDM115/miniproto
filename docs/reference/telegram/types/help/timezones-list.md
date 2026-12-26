---
title: "help.timezonesList"
description: "Telegram type help.timezonesList returning help.TimezonesList."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "help.timezonesList"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "help"
layer: 238
schema_source: "tdlib"
constructor_id: "0x7b74ed71"
---

## Signature

```tl
help.timezonesList#7b74ed71 timezones:Vector<Timezone> hash:int = help.TimezonesList;
```

## Result type

`help.TimezonesList`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| timezones | Vector<Timezone> | — | — |  |
| hash | int | — | — |  |

## Python binding

```python
from miniproto.raw.types import HelpTimezonesList
```

Public access: `miniproto.raw.types.HelpTimezonesList`.

## Result family

[`help.TimezonesList`](/reference/telegram/types/results/help-timezones-list/)

## Relationships

- Result family: [`help.TimezonesList`](/reference/telegram/types/results/help-timezones-list/)
- Related constructors: [`help.timezonesListNotModified`](/reference/telegram/types/help/timezones-list-not-modified/)
- Returned by: [`help.getTimezonesList()`](/reference/telegram/functions/help/get-timezones-list/)

[Schema sources](/reference/telegram/#provenance)
