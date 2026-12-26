# storyItem

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/story-item/

## Signature

```tl
storyItem#16a4b93c flags:# pinned:flags.5?true public:flags.7?true close_friends:flags.8?true min:flags.9?true noforwards:flags.10?true edited:flags.11?true contacts:flags.12?true selected_contacts:flags.13?true out:flags.16?true id:int date:int from_id:flags.18?Peer fwd_from:flags.17?StoryFwdHeader expire_date:int caption:flags.0?string entities:flags.1?Vector<MessageEntity> media:MessageMedia media_areas:flags.14?Vector<MediaArea> privacy:flags.2?Vector<PrivacyRule> views:flags.3?StoryViews sent_reaction:flags.15?Reaction albums:flags.19?Vector<int> music:flags.20?Document = StoryItem;
```

## Result type

`StoryItem`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| pinned | flags.5?true | flags.5 | — |  |
| public | flags.7?true | flags.7 | — |  |
| close_friends | flags.8?true | flags.8 | — |  |
| min | flags.9?true | flags.9 | — |  |
| noforwards | flags.10?true | flags.10 | — |  |
| edited | flags.11?true | flags.11 | — |  |
| contacts | flags.12?true | flags.12 | — |  |
| selected_contacts | flags.13?true | flags.13 | — |  |
| out | flags.16?true | flags.16 | — |  |
| id | int | — | — |  |
| date | int | — | — |  |
| from_id | flags.18?Peer | flags.18 | — |  |
| fwd_from | flags.17?StoryFwdHeader | flags.17 | — |  |
| expire_date | int | — | — |  |
| caption | flags.0?string | flags.0 | — |  |
| entities | flags.1?Vector<MessageEntity> | flags.1 | — |  |
| media | MessageMedia | — | — |  |
| media_areas | flags.14?Vector<MediaArea> | flags.14 | — |  |
| privacy | flags.2?Vector<PrivacyRule> | flags.2 | — |  |
| views | flags.3?StoryViews | flags.3 | — |  |
| sent_reaction | flags.15?Reaction | flags.15 | — |  |
| albums | flags.19?Vector<int> | flags.19 | — |  |
| music | flags.20?Document | flags.20 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| pinned | 5 | Controlled by `flags`; present when this bit is set. |
| public | 7 | Controlled by `flags`; present when this bit is set. |
| close_friends | 8 | Controlled by `flags`; present when this bit is set. |
| min | 9 | Controlled by `flags`; present when this bit is set. |
| noforwards | 10 | Controlled by `flags`; present when this bit is set. |
| edited | 11 | Controlled by `flags`; present when this bit is set. |
| contacts | 12 | Controlled by `flags`; present when this bit is set. |
| selected_contacts | 13 | Controlled by `flags`; present when this bit is set. |
| out | 16 | Controlled by `flags`; present when this bit is set. |
| from_id | 18 | Controlled by `flags`; present when this bit is set. |
| fwd_from | 17 | Controlled by `flags`; present when this bit is set. |
| caption | 0 | Controlled by `flags`; present when this bit is set. |
| entities | 1 | Controlled by `flags`; present when this bit is set. |
| media_areas | 14 | Controlled by `flags`; present when this bit is set. |
| privacy | 2 | Controlled by `flags`; present when this bit is set. |
| views | 3 | Controlled by `flags`; present when this bit is set. |
| sent_reaction | 15 | Controlled by `flags`; present when this bit is set. |
| albums | 19 | Controlled by `flags`; present when this bit is set. |
| music | 20 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import StoryItem
```

Public access: `miniproto.raw.types.StoryItem`.

## Result family

[`StoryItem`](https://edm115.github.io/miniproto/reference/telegram/types/results/story-item.md)

## Relationships

- Result family: [`StoryItem`](https://edm115.github.io/miniproto/reference/telegram/types/results/story-item.md)
- Related constructors: [`storyItemDeleted`](https://edm115.github.io/miniproto/reference/telegram/types/base/story-item-deleted.md), [`storyItemSkipped`](https://edm115.github.io/miniproto/reference/telegram/types/base/story-item-skipped.md)
- Accepted by: [`foundStory`](https://edm115.github.io/miniproto/reference/telegram/types/base/found-story.md), [`messageMediaStory`](https://edm115.github.io/miniproto/reference/telegram/types/base/message-media-story.md), [`peerStories`](https://edm115.github.io/miniproto/reference/telegram/types/base/peer-stories.md), [`publicForwardStory`](https://edm115.github.io/miniproto/reference/telegram/types/base/public-forward-story.md), [`stories.stories`](https://edm115.github.io/miniproto/reference/telegram/types/stories/stories.md), [`storyReactionPublicRepost`](https://edm115.github.io/miniproto/reference/telegram/types/base/story-reaction-public-repost.md), [`storyViewPublicRepost`](https://edm115.github.io/miniproto/reference/telegram/types/base/story-view-public-repost.md), [`updateStory`](https://edm115.github.io/miniproto/reference/telegram/types/base/update-story.md), [`webPageAttributeStory`](https://edm115.github.io/miniproto/reference/telegram/types/base/web-page-attribute-story.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
