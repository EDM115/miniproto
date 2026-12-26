---
title: "miniproto.session.models.DCOption"
description: "One validated Telegram data-centre endpoint and optional transport secret."
generated: true
editUrl: false
language: "python"
kind: "class"
qualified_name: "miniproto.session.models.DCOption"
source_path: "src/miniproto/session/models.py"
source_url: "https://github.com/EDM115/miniproto/blob/master/src/miniproto/session/models.py#L72"
aliases: ["miniproto.DCOption","miniproto.session.DCOption"]
module: "miniproto.session.models"
---

## `miniproto.session.models.DCOption`

```python
DCOption(id: int, ip_address: str, port: int, ipv6: bool = False, media_only: bool = False, cdn: bool = False, tcpo_only: bool = False, static: bool = False, secret: bytes | None = None, this_port_only: bool = False) -> None
```

One validated Telegram data-centre endpoint and optional transport secret.

**Attributes:**

- **id** (<code>int</code>) – Positive data-centre identifier.
- **ip_address** (<code>str</code>) – Non-empty endpoint address.
- **port** (<code>int</code>) – Endpoint TCP port from 1 through 65535.
- **ipv6** (<code>bool</code>) – Whether the address is IPv6.
- **media_only** (<code>bool</code>) – Whether this endpoint serves only media requests.
- **cdn** (<code>bool</code>) – Whether this endpoint belongs to Telegram's CDN trust domain.
- **tcpo_only** (<code>bool</code>) – Whether this endpoint is TCP-obfuscated-only.
- **static** (<code>bool</code>) – Whether Telegram marks this option static.
- **secret** (<code>bytes | None</code>) – Optional copied transport secret, hidden from `repr`.
- **this_port_only** (<code>bool</code>) – Whether Telegram restricts this address to the advertised port.

**Raises:**

- <code>ValueError</code> – If the ID, address or port is invalid.
