---
title: "Telegram functions: contacts"
description: "Telegram functions in the contacts namespace."
generated: true
editUrl: false
language: "telegram"
kind: "index"
qualified_name: "telegram.functions.contacts"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "contacts"
layer: 238
schema_source: "tdlib"
---

## Declarations

- [`contacts.acceptContact()`](/reference/telegram/functions/contacts/accept-contact/): `Updates`
- [`contacts.addContact()`](/reference/telegram/functions/contacts/add-contact/): `Updates`
- [`contacts.block()`](/reference/telegram/functions/contacts/block/): `Bool`
- [`contacts.blockFromReplies()`](/reference/telegram/functions/contacts/block-from-replies/): `Updates`
- [`contacts.deleteByPhones()`](/reference/telegram/functions/contacts/delete-by-phones/): `Bool`
- [`contacts.deleteContacts()`](/reference/telegram/functions/contacts/delete-contacts/): `Updates`
- [`contacts.editCloseFriends()`](/reference/telegram/functions/contacts/edit-close-friends/): `Bool`
- [`contacts.exportContactToken()`](/reference/telegram/functions/contacts/export-contact-token/): `ExportedContactToken`
- [`contacts.exportNoPaidMessagesToken()`](/reference/telegram/functions/contacts/export-no-paid-messages-token/): `ExportedNoPaidMessagesToken`
- [`contacts.getBirthdays()`](/reference/telegram/functions/contacts/get-birthdays/): `contacts.ContactBirthdays`
- [`contacts.getBlocked()`](/reference/telegram/functions/contacts/get-blocked/): `contacts.Blocked`
- [`contacts.getContactIDs()`](/reference/telegram/functions/contacts/get-contact-ids/): `Vector<int>`
- [`contacts.getContacts()`](/reference/telegram/functions/contacts/get-contacts/): `contacts.Contacts`
- [`contacts.getLocated()`](/reference/telegram/functions/contacts/get-located/): `Updates`
- [`contacts.getSaved()`](/reference/telegram/functions/contacts/get-saved/): `Vector<SavedContact>`
- [`contacts.getSponsoredPeers()`](/reference/telegram/functions/contacts/get-sponsored-peers/): `contacts.SponsoredPeers`
- [`contacts.getStatuses()`](/reference/telegram/functions/contacts/get-statuses/): `Vector<ContactStatus>`
- [`contacts.getTopPeers()`](/reference/telegram/functions/contacts/get-top-peers/): `contacts.TopPeers`
- [`contacts.importContactToken()`](/reference/telegram/functions/contacts/import-contact-token/): `User`
- [`contacts.importContacts()`](/reference/telegram/functions/contacts/import-contacts/): `contacts.ImportedContacts`
- [`contacts.importNoPaidMessagesToken()`](/reference/telegram/functions/contacts/import-no-paid-messages-token/): `User`
- [`contacts.resetSaved()`](/reference/telegram/functions/contacts/reset-saved/): `Bool`
- [`contacts.resetTopPeerRating()`](/reference/telegram/functions/contacts/reset-top-peer-rating/): `Bool`
- [`contacts.resolvePhone()`](/reference/telegram/functions/contacts/resolve-phone/): `contacts.ResolvedPeer`
- [`contacts.resolveUsername()`](/reference/telegram/functions/contacts/resolve-username/): `contacts.ResolvedPeer`
- [`contacts.search()`](/reference/telegram/functions/contacts/search/): `contacts.Found`
- [`contacts.setBlocked()`](/reference/telegram/functions/contacts/set-blocked/): `Bool`
- [`contacts.toggleTopPeers()`](/reference/telegram/functions/contacts/toggle-top-peers/): `Bool`
- [`contacts.unblock()`](/reference/telegram/functions/contacts/unblock/): `Bool`
- [`contacts.updateContactNote()`](/reference/telegram/functions/contacts/update-contact-note/): `Bool`
