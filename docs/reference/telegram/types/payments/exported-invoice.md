---
title: "payments.exportedInvoice"
description: "Telegram type payments.exportedInvoice returning payments.ExportedInvoice."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "payments.exportedInvoice"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "payments"
layer: 238
schema_source: "tdlib"
constructor_id: "0xaed0cbd9"
---

## Signature

```tl
payments.exportedInvoice#aed0cbd9 url:string = payments.ExportedInvoice;
```

## Result type

`payments.ExportedInvoice`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| url | string | — | — |  |

## Python binding

```python
from miniproto.raw.types import PaymentsExportedInvoice
```

Public access: `miniproto.raw.types.PaymentsExportedInvoice`.

## Result family

[`payments.ExportedInvoice`](/reference/telegram/types/results/payments-exported-invoice/)

## Relationships

- Result family: [`payments.ExportedInvoice`](/reference/telegram/types/results/payments-exported-invoice/)
- Returned by: [`payments.exportInvoice()`](/reference/telegram/functions/payments/export-invoice/)

[Schema sources](/reference/telegram/#provenance)
