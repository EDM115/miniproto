---
title: Recipes
description: Focused patterns for authorization, raw requests, sends, transfers, offline tests, benchmarks and deployment.
slug: /recipes/
generated: false
---

These recipes adapt the public SDK API for common tasks. They assume application credentials are protected and a client is managed with `async with` or equivalent explicit cleanup.

- [Run the standalone Python examples](./examples.md)
- [Build the private checklist bot](../tutorial/index.md)
- [Authorize without logging secrets](../start/authentication.md)
- [Invoke a raw Telegram function](../concepts/raw-api.md)
- [Send text with result semantics](../start/high-level-operation.md)
- [Stream and schedule downloads](./transfers.md)
- [Run fake-server tests](./fake-server-tests.md)
- [Run deterministic benchmarks](../guides/performance-and-benchmarks.md)
- [Deploy a durable client](../guides/production-operation.md)

For detailed transfer behavior, destinations, integrity verification and CDN handling, see [Media Primitives](../guides/media.md). For session material and redaction, see [Session Security](../guides/session-security.md). For Layer provenance and generated names, see [Raw API](../concepts/raw-api.md).
