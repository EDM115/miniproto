# FILEREF_UPGRADE_NEEDED

Source: https://edm115.github.io/miniproto/reference/telegram/errors/fileref-upgrade-needed/

The client has to be updated in order to support [file references](https://core.telegram.org/api/file-references).

## Error details

- code: 406
- parameterized: no
- mapped methods: [`upload.getFile()`](https://edm115.github.io/miniproto/reference/telegram/functions/upload/get-file.md)

## Python error class

```python
from miniproto.errors import FilerefUpgradeNeeded
```

Public access: `miniproto.errors.FilerefUpgradeNeeded`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
