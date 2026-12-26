# chatlists.getExportedInvites()

Source: https://edm115.github.io/miniproto/reference/telegram/functions/chatlists/get-exported-invites/

## Signature

```tl
chatlists.getExportedInvites#ce03da83 chatlist:InputChatlist = chatlists.ExportedInvites;
```

## Result type

`chatlists.ExportedInvites`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| chatlist | InputChatlist | — | — |  |

## Python binding

```python
from miniproto.raw.functions import ChatlistsGetExportedInvites
```

Public access: `miniproto.raw.functions.ChatlistsGetExportedInvites`.

## Result family

[`chatlists.ExportedInvites`](https://edm115.github.io/miniproto/reference/telegram/types/results/chatlists-exported-invites.md)

## RPC errors

| Code | Error | Description |
| ---: | --- | --- |
| 400 | [`BUSINESS_CONNECTION_NOT_ALLOWED`](https://edm115.github.io/miniproto/reference/telegram/errors/business-connection-not-allowed.md) | This method was invoked over a business connection using [invokeWithBusinessConnection](https://core.telegram.org/api/business#connected-bots), but either (1) we're a user, and users cannot invoke methods over a business connection; (2) we're a bot, but business mode was disabled in @botfather or (3); we're a bot, but this method cannot be invoked over a business connection. |
| 400 | [`FILTER_ID_INVALID`](https://edm115.github.io/miniproto/reference/telegram/errors/filter-id-invalid.md) | The specified filter ID is invalid. |
| 401 | [`AUTH_KEY_UNREGISTERED`](https://edm115.github.io/miniproto/reference/telegram/errors/auth-key-unregistered.md) | The specified authorization key is not registered in the system (for example, a PFS temporary key has expired). |

## Accepted types

[`InputChatlist`](https://edm115.github.io/miniproto/reference/telegram/types/results/input-chatlist.md)
Known selected constructors: [`inputChatlistDialogFilter`](https://edm115.github.io/miniproto/reference/telegram/types/base/input-chatlist-dialog-filter.md)

## Returned types

[`chatlists.ExportedInvites`](https://edm115.github.io/miniproto/reference/telegram/types/results/chatlists-exported-invites.md)
Known selected constructors: [`chatlists.exportedInvites`](https://edm115.github.io/miniproto/reference/telegram/types/chatlists/exported-invites.md)

## Related methods

[`chatlists.deleteExportedInvite()`](https://edm115.github.io/miniproto/reference/telegram/functions/chatlists/delete-exported-invite.md), [`chatlists.editExportedInvite()`](https://edm115.github.io/miniproto/reference/telegram/functions/chatlists/edit-exported-invite.md), [`chatlists.exportChatlistInvite()`](https://edm115.github.io/miniproto/reference/telegram/functions/chatlists/export-chatlist-invite.md), [`chatlists.getChatlistUpdates()`](https://edm115.github.io/miniproto/reference/telegram/functions/chatlists/get-chatlist-updates.md), [`chatlists.getLeaveChatlistSuggestions()`](https://edm115.github.io/miniproto/reference/telegram/functions/chatlists/get-leave-chatlist-suggestions.md), [`chatlists.hideChatlistUpdates()`](https://edm115.github.io/miniproto/reference/telegram/functions/chatlists/hide-chatlist-updates.md), [`chatlists.joinChatlistUpdates()`](https://edm115.github.io/miniproto/reference/telegram/functions/chatlists/join-chatlist-updates.md), [`chatlists.leaveChatlist()`](https://edm115.github.io/miniproto/reference/telegram/functions/chatlists/leave-chatlist.md)

## Availability evidence

- user only

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
