# STARREF_PERMILLE_TOO_LOW

Source: https://edm115.github.io/miniproto/reference/telegram/errors/starref-permille-too-low/

The specified commission_permille is too low: the minimum and maximum values for this parameter are contained in the [starref_min_commission_permille](https://core.telegram.org/api/config#starref-min-commission-permille) and [starref_max_commission_permille](https://core.telegram.org/api/config#starref-max-commission-permille) client configuration parameters.

## Error details

- code: 400
- parameterized: no
- mapped methods: [`bots.updateStarRefProgram()`](https://edm115.github.io/miniproto/reference/telegram/functions/bots/update-star-ref-program.md)

## Python error class

```python
from miniproto.errors import StarrefPermilleTooLow
```

Public access: `miniproto.errors.StarrefPermilleTooLow`.

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
