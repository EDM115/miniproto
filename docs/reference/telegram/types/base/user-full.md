---
title: "userFull"
description: "Telegram type userFull returning UserFull."
generated: true
editUrl: false
language: "telegram"
kind: "type"
qualified_name: "userFull"
source_path: "tools/schema/schema.json"
source_url: "https://github.com/EDM115/miniproto/blob/master/tools/schema/schema.json"
namespace: "base"
layer: 238
schema_source: "tdlib"
constructor_id: "0x12c774ad"
---

## Signature

```tl
userFull#12c774ad flags:# blocked:flags.0?true phone_calls_available:flags.4?true phone_calls_private:flags.5?true can_pin_message:flags.7?true has_scheduled:flags.12?true video_calls_available:flags.13?true voice_messages_forbidden:flags.20?true translations_disabled:flags.23?true stories_pinned_available:flags.26?true blocked_my_stories_from:flags.27?true wallpaper_overridden:flags.28?true contact_require_premium:flags.29?true read_dates_private:flags.30?true flags2:# sponsored_enabled:flags2.7?true can_view_revenue:flags2.9?true bot_can_manage_emoji_status:flags2.10?true display_gifts_button:flags2.16?true noforwards_my_enabled:flags2.23?true noforwards_peer_enabled:flags2.24?true unofficial_security_risk:flags2.26?true id:long about:flags.1?string settings:PeerSettings personal_photo:flags.21?Photo profile_photo:flags.2?Photo fallback_photo:flags.22?Photo notify_settings:PeerNotifySettings bot_info:flags.3?BotInfo pinned_msg_id:flags.6?int common_chats_count:int folder_id:flags.11?int ttl_period:flags.14?int theme:flags.15?ChatTheme private_forward_name:flags.16?string bot_group_admin_rights:flags.17?ChatAdminRights bot_broadcast_admin_rights:flags.18?ChatAdminRights wallpaper:flags.24?WallPaper stories:flags.25?PeerStories business_work_hours:flags2.0?BusinessWorkHours business_location:flags2.1?BusinessLocation business_greeting_message:flags2.2?BusinessGreetingMessage business_away_message:flags2.3?BusinessAwayMessage business_intro:flags2.4?BusinessIntro birthday:flags2.5?Birthday personal_channel_id:flags2.6?long personal_channel_message:flags2.6?int stargifts_count:flags2.8?int starref_program:flags2.11?StarRefProgram bot_verification:flags2.12?BotVerification send_paid_messages_stars:flags2.14?long disallowed_gifts:flags2.15?DisallowedGiftsSettings stars_rating:flags2.17?StarsRating stars_my_pending_rating:flags2.18?StarsRating stars_my_pending_rating_date:flags2.18?int main_tab:flags2.20?ProfileTab saved_music:flags2.21?Document note:flags2.22?TextWithEntities bot_manager_id:flags2.25?long wallet_card:flags2.19?wallet.Card share_theme:flags2.27?ShareTheme bot_profile_widget:flags2.28?BotProfileWidget = UserFull;
```

## Result type

`UserFull`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| blocked | flags.0?true | flags.0 | — |  |
| phone_calls_available | flags.4?true | flags.4 | — |  |
| phone_calls_private | flags.5?true | flags.5 | — |  |
| can_pin_message | flags.7?true | flags.7 | — |  |
| has_scheduled | flags.12?true | flags.12 | — |  |
| video_calls_available | flags.13?true | flags.13 | — |  |
| voice_messages_forbidden | flags.20?true | flags.20 | — |  |
| translations_disabled | flags.23?true | flags.23 | — |  |
| stories_pinned_available | flags.26?true | flags.26 | — |  |
| blocked_my_stories_from | flags.27?true | flags.27 | — |  |
| wallpaper_overridden | flags.28?true | flags.28 | — |  |
| contact_require_premium | flags.29?true | flags.29 | — |  |
| read_dates_private | flags.30?true | flags.30 | — |  |
| flags2 | # | flag word | — |  |
| sponsored_enabled | flags2.7?true | flags2.7 | — |  |
| can_view_revenue | flags2.9?true | flags2.9 | — |  |
| bot_can_manage_emoji_status | flags2.10?true | flags2.10 | — |  |
| display_gifts_button | flags2.16?true | flags2.16 | — |  |
| noforwards_my_enabled | flags2.23?true | flags2.23 | — |  |
| noforwards_peer_enabled | flags2.24?true | flags2.24 | — |  |
| unofficial_security_risk | flags2.26?true | flags2.26 | — |  |
| id | long | — | — |  |
| about | flags.1?string | flags.1 | — |  |
| settings | PeerSettings | — | — |  |
| personal_photo | flags.21?Photo | flags.21 | — |  |
| profile_photo | flags.2?Photo | flags.2 | — |  |
| fallback_photo | flags.22?Photo | flags.22 | — |  |
| notify_settings | PeerNotifySettings | — | — |  |
| bot_info | flags.3?BotInfo | flags.3 | — |  |
| pinned_msg_id | flags.6?int | flags.6 | — |  |
| common_chats_count | int | — | — |  |
| folder_id | flags.11?int | flags.11 | — |  |
| ttl_period | flags.14?int | flags.14 | — |  |
| theme | flags.15?ChatTheme | flags.15 | — |  |
| private_forward_name | flags.16?string | flags.16 | — |  |
| bot_group_admin_rights | flags.17?ChatAdminRights | flags.17 | — |  |
| bot_broadcast_admin_rights | flags.18?ChatAdminRights | flags.18 | — |  |
| wallpaper | flags.24?WallPaper | flags.24 | — |  |
| stories | flags.25?PeerStories | flags.25 | — |  |
| business_work_hours | flags2.0?BusinessWorkHours | flags2.0 | — |  |
| business_location | flags2.1?BusinessLocation | flags2.1 | — |  |
| business_greeting_message | flags2.2?BusinessGreetingMessage | flags2.2 | — |  |
| business_away_message | flags2.3?BusinessAwayMessage | flags2.3 | — |  |
| business_intro | flags2.4?BusinessIntro | flags2.4 | — |  |
| birthday | flags2.5?Birthday | flags2.5 | — |  |
| personal_channel_id | flags2.6?long | flags2.6 | — |  |
| personal_channel_message | flags2.6?int | flags2.6 | — |  |
| stargifts_count | flags2.8?int | flags2.8 | — |  |
| starref_program | flags2.11?StarRefProgram | flags2.11 | — |  |
| bot_verification | flags2.12?BotVerification | flags2.12 | — |  |
| send_paid_messages_stars | flags2.14?long | flags2.14 | — |  |
| disallowed_gifts | flags2.15?DisallowedGiftsSettings | flags2.15 | — |  |
| stars_rating | flags2.17?StarsRating | flags2.17 | — |  |
| stars_my_pending_rating | flags2.18?StarsRating | flags2.18 | — |  |
| stars_my_pending_rating_date | flags2.18?int | flags2.18 | — |  |
| main_tab | flags2.20?ProfileTab | flags2.20 | — |  |
| saved_music | flags2.21?Document | flags2.21 | — |  |
| note | flags2.22?TextWithEntities | flags2.22 | — |  |
| bot_manager_id | flags2.25?long | flags2.25 | — |  |
| wallet_card | flags2.19?wallet.Card | flags2.19 | — |  |
| share_theme | flags2.27?ShareTheme | flags2.27 | — |  |
| bot_profile_widget | flags2.28?BotProfileWidget | flags2.28 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| blocked | 0 | Controlled by `flags`; present when this bit is set. |
| phone_calls_available | 4 | Controlled by `flags`; present when this bit is set. |
| phone_calls_private | 5 | Controlled by `flags`; present when this bit is set. |
| can_pin_message | 7 | Controlled by `flags`; present when this bit is set. |
| has_scheduled | 12 | Controlled by `flags`; present when this bit is set. |
| video_calls_available | 13 | Controlled by `flags`; present when this bit is set. |
| voice_messages_forbidden | 20 | Controlled by `flags`; present when this bit is set. |
| translations_disabled | 23 | Controlled by `flags`; present when this bit is set. |
| stories_pinned_available | 26 | Controlled by `flags`; present when this bit is set. |
| blocked_my_stories_from | 27 | Controlled by `flags`; present when this bit is set. |
| wallpaper_overridden | 28 | Controlled by `flags`; present when this bit is set. |
| contact_require_premium | 29 | Controlled by `flags`; present when this bit is set. |
| read_dates_private | 30 | Controlled by `flags`; present when this bit is set. |
| sponsored_enabled | 7 | Controlled by `flags2`; present when this bit is set. |
| can_view_revenue | 9 | Controlled by `flags2`; present when this bit is set. |
| bot_can_manage_emoji_status | 10 | Controlled by `flags2`; present when this bit is set. |
| display_gifts_button | 16 | Controlled by `flags2`; present when this bit is set. |
| noforwards_my_enabled | 23 | Controlled by `flags2`; present when this bit is set. |
| noforwards_peer_enabled | 24 | Controlled by `flags2`; present when this bit is set. |
| unofficial_security_risk | 26 | Controlled by `flags2`; present when this bit is set. |
| about | 1 | Controlled by `flags`; present when this bit is set. |
| personal_photo | 21 | Controlled by `flags`; present when this bit is set. |
| profile_photo | 2 | Controlled by `flags`; present when this bit is set. |
| fallback_photo | 22 | Controlled by `flags`; present when this bit is set. |
| bot_info | 3 | Controlled by `flags`; present when this bit is set. |
| pinned_msg_id | 6 | Controlled by `flags`; present when this bit is set. |
| folder_id | 11 | Controlled by `flags`; present when this bit is set. |
| ttl_period | 14 | Controlled by `flags`; present when this bit is set. |
| theme | 15 | Controlled by `flags`; present when this bit is set. |
| private_forward_name | 16 | Controlled by `flags`; present when this bit is set. |
| bot_group_admin_rights | 17 | Controlled by `flags`; present when this bit is set. |
| bot_broadcast_admin_rights | 18 | Controlled by `flags`; present when this bit is set. |
| wallpaper | 24 | Controlled by `flags`; present when this bit is set. |
| stories | 25 | Controlled by `flags`; present when this bit is set. |
| business_work_hours | 0 | Controlled by `flags2`; present when this bit is set. |
| business_location | 1 | Controlled by `flags2`; present when this bit is set. |
| business_greeting_message | 2 | Controlled by `flags2`; present when this bit is set. |
| business_away_message | 3 | Controlled by `flags2`; present when this bit is set. |
| business_intro | 4 | Controlled by `flags2`; present when this bit is set. |
| birthday | 5 | Controlled by `flags2`; present when this bit is set. |
| personal_channel_id | 6 | Controlled by `flags2`; present when this bit is set. |
| personal_channel_message | 6 | Controlled by `flags2`; present when this bit is set. |
| stargifts_count | 8 | Controlled by `flags2`; present when this bit is set. |
| starref_program | 11 | Controlled by `flags2`; present when this bit is set. |
| bot_verification | 12 | Controlled by `flags2`; present when this bit is set. |
| send_paid_messages_stars | 14 | Controlled by `flags2`; present when this bit is set. |
| disallowed_gifts | 15 | Controlled by `flags2`; present when this bit is set. |
| stars_rating | 17 | Controlled by `flags2`; present when this bit is set. |
| stars_my_pending_rating | 18 | Controlled by `flags2`; present when this bit is set. |
| stars_my_pending_rating_date | 18 | Controlled by `flags2`; present when this bit is set. |
| main_tab | 20 | Controlled by `flags2`; present when this bit is set. |
| saved_music | 21 | Controlled by `flags2`; present when this bit is set. |
| note | 22 | Controlled by `flags2`; present when this bit is set. |
| bot_manager_id | 25 | Controlled by `flags2`; present when this bit is set. |
| wallet_card | 19 | Controlled by `flags2`; present when this bit is set. |
| share_theme | 27 | Controlled by `flags2`; present when this bit is set. |
| bot_profile_widget | 28 | Controlled by `flags2`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import UserFull
```

Public access: `miniproto.raw.types.UserFull`.

## Result family

[`UserFull`](/reference/telegram/types/results/user-full/)

## Relationships

- Result family: [`UserFull`](/reference/telegram/types/results/user-full/)
- Accepted by: [`users.userFull`](/reference/telegram/types/users/user-full/)

[Schema sources](/reference/telegram/#provenance)
