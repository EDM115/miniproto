---
title: "Resolve users, chats and channels"
description: "Address the right Telegram conversation, recognize minimal peers and keep access hashes scoped to the login."
slug: /guides/peers/
generated: false
---

A **peer** identifies a conversation. A positive integer alone can match a user, a basic group or a channel. Telegram also uses an access hash to address many users and channels. miniproto stores observed addresses with the login that received them.

## Choose an unambiguous address

| You have                                                 | Pass to the client                                                                        |
| -------------------------------------------------------- | ----------------------------------------------------------------------------------------- |
| A message                                                | `message.peer`                                                                            |
| Your own user account's Saved Messages                   | `"me"`                                                                                    |
| A public username                                        | `"@username"` or a supported public `t.me` link                                           |
| A private user ID and a bot that has permission to reply | `Peer(id=user_id, kind="user")`                                                           |
| A basic group or channel                                 | The observed peer, a signed Telegram dialog ID or a typed `Peer` with the positive raw ID |
| A phone number                                           | A `+`-prefixed number already in the local cache                                          |

A bare positive ID tries the available identities in the session. A user account can seed up to 100 dialogs on a miss. Bots need a known peer kind or signed chat ID on a miss. Telegram can still refuse the request. A bot cannot start a conversation simply by knowing someone's ID.

## Use the peer from a message

```python
from miniproto import Client, NewMessage
from miniproto.raw import types


def register_ping(client: Client, owner: int) -> None:
    @client.on(NewMessage)
    async def ping(event: NewMessage) -> None:
        message = event.message
        if message is None or message.peer.kind != "user" or message.peer.id != owner:
            return
        if not isinstance(message.raw, types.Message) or message.raw.out:
            return
        if message.text == "/ping" and message.raw.fwd_from is None:
            await client.send_message(message.peer, "Pong")
```

Register before connecting. For a full private bot with identity checks and support for compact updates, see [the checklist example](../tutorial/source.md).

## Resolve a value before a raw call

```python
from miniproto import Client
from miniproto.peers import input_channel_from_peer
from miniproto.raw import functions


async def channel_details(client: Client, username: str) -> object:
    peer = await client.resolve_peer(username)
    if peer.kind != "channel":
        raise ValueError("Choose a channel or supergroup")
    return await client.invoke(functions.ChannelsGetFullChannel(channel=input_channel_from_peer(peer)))
```

Use `input_peer_from_peer()`, `input_user_from_peer()` or `input_channel_from_peer()` according to the raw method's signature. A public link with `direct` must resolve to the channel's linked direct-message chat. An invite or an unrelated deep-link action will never join a chat as a side effect of peer lookup.  
The lookup index keeps active usernames, aliases and local phone numbers. A fresh username has a 24-hour lookup lifetime. Minimal updates and full replacements have different rules for expiring or clearing those names. See [Telegram's peer database](https://core.telegram.org/api/peers).

## When you only have a minimal peer

Telegram can send a minimal user or channel with an access hash limited to profile photos. A normal call needs a full hash or a usable source message. When the client sees the peer alongside a matching sender, forward or mention, it can store a source in `Peer.from_message` and build a from-message input. A deleted or inaccessible containing message may still require a fresh lookup.  
Use `await client.resolve_peer_photo_location(peer, photo_id, big=True)` when you need the picture. Pass the resulting location to `client.download_media()`. Never reuse that restricted photo hash as an ordinary input credential.  
Bot fallback inputs can carry a zero hash where Telegram permits it. The cache keeps an observed full hash when available. Community records use the channel input shape for methods that take an `InputChannel`. Access to a community does not imply that you can send to it.  
Keep any manually constructed peer, location, message reference and file ID tied to its issuing session. For tests, give each account its own storage. See [Telegram's minimal constructors](https://core.telegram.org/api/min) and [the peer-cache measurements](../blog/peer-cache.md).
