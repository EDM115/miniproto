---
title: "chatlists.getLeaveChatlistSuggestions"
description: "Telegram function chatlists.getLeaveChatlistSuggestions() returning Vector<Peer>."
generated: true
editUrl: false
language: "telegram"
kind: "function"
qualified_name: "chatlists.getLeaveChatlistSuggestions"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "chatlists"
layer: 238
schema_source: "tdlib"
constructor_id: "0xfdbcd714"
---

## Signature

```tl
chatlists.getLeaveChatlistSuggestions#fdbcd714 chatlist:InputChatlist = Vector<Peer>;
```

## Result type

`Vector<Peer>`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| chatlist | InputChatlist | — | — |  |

## Python binding

```python
from miniproto.raw.functions import ChatlistsGetLeaveChatlistSuggestions
```

Public access: `miniproto.raw.functions.ChatlistsGetLeaveChatlistSuggestions`.

## Result family

[`Peer`](/reference/telegram/types/results/peer/)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](/reference/telegram/errors/business-connection-not-allowed/) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`FILTER_ID_INVALID`](/reference/telegram/errors/filter-id-invalid/) | The specified filter ID is invalid. |
| 400 | [`FILTER_NOT_SUPPORTED`](/reference/telegram/errors/filter-not-supported/) | The specified filter cannot be used in this context. |
| 401 | [`AUTH_KEY_UNREGISTERED`](/reference/telegram/errors/auth-key-unregistered/) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

[`InputChatlist`](/reference/telegram/types/results/input-chatlist/)
Known selected constructors: [`inputChatlistDialogFilter`](/reference/telegram/types/base/input-chatlist-dialog-filter/)

## Returned types

[`Peer`](/reference/telegram/types/results/peer/)
Known selected constructors: [`peerChannel`](/reference/telegram/types/base/peer-channel/), [`peerChat`](/reference/telegram/types/base/peer-chat/), [`peerUser`](/reference/telegram/types/base/peer-user/)

## Related methods

[`chatlists.deleteExportedInvite()`](/reference/telegram/functions/chatlists/delete-exported-invite/), [`chatlists.editExportedInvite()`](/reference/telegram/functions/chatlists/edit-exported-invite/), [`chatlists.exportChatlistInvite()`](/reference/telegram/functions/chatlists/export-chatlist-invite/), [`chatlists.getChatlistUpdates()`](/reference/telegram/functions/chatlists/get-chatlist-updates/), [`chatlists.getExportedInvites()`](/reference/telegram/functions/chatlists/get-exported-invites/), [`chatlists.hideChatlistUpdates()`](/reference/telegram/functions/chatlists/hide-chatlist-updates/), [`chatlists.joinChatlistUpdates()`](/reference/telegram/functions/chatlists/join-chatlist-updates/), [`chatlists.leaveChatlist()`](/reference/telegram/functions/chatlists/leave-chatlist/)

## Availability evidence

- user only

[Schema sources](/reference/telegram/#provenance)
