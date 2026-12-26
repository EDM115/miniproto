# MEDIA_VIDEO_STORY_MISSING

Source: https://edm115.github.io/miniproto/reference/telegram/errors/media-video-story-missing/

A non-story video cannot be repubblished as a story (emitted when trying to resend a non-story video as a story using inputDocument).

## Error details

- code: 400
- parameterized: no
- mapped methods: [`stories.sendStory()`](https://edm115.github.io/miniproto/reference/telegram/functions/stories/send-story.md)

## Python error class

```python
from miniproto.errors import MediaVideoStoryMissing
```

Public access: `miniproto.errors.MediaVideoStoryMissing`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
