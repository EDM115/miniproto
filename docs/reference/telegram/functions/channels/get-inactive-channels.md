---
title: "channels.getInactiveChannels"
description: "Telegram function channels.getInactiveChannels() returning messages.InactiveChats."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "channels.getInactiveChannels"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "channels"
layer: 238
schema_source: "tdlib"
constructor_id: "0x11e831ee"
---

## Signature

```tl
channels.getInactiveChannels#11e831ee = messages.InactiveChats;
```

## Result type

`messages.InactiveChats`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| — | — | — | — | This declaration has no parameters. |

## Python binding

```python
from miniproto.raw.functions import ChannelsGetInactiveChannels
```

Public access: `miniproto.raw.functions.ChannelsGetInactiveChannels`.

## Result family

[`messages.InactiveChats`](/reference/telegram/types/results/messages-inactive-chats/)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](/reference/telegram/errors/business-connection-not-allowed/) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 401 | [`AUTH_KEY_UNREGISTERED`](/reference/telegram/errors/auth-key-unregistered/) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

No non-primitive type relationships were found.


## Returned types

[`messages.InactiveChats`](/reference/telegram/types/results/messages-inactive-chats/)
Known selected constructors: [`messages.inactiveChats`](/reference/telegram/types/messages/inactive-chats/)

## Availability evidence

- user only

[Schema sources](/reference/telegram/#provenance)
