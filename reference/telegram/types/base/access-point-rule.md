# accessPointRule

Source: https://edm115.github.io/miniproto/reference/telegram/types/base/access-point-rule/

## Signature

```tl
accessPointRule#4679b65f phone_prefix_rules:string dc_id:int ips:vector<IpPort> = AccessPointRule;
```

## Result type

`AccessPointRule`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| phone_prefix_rules | string | — | — |  |
| dc_id | int | — | — |  |
| ips | vector<IpPort> | — | — |  |

## Python binding

```python
from miniproto.raw.types import AccessPointRule
```

Public access: `miniproto.raw.types.AccessPointRule`.

## Result family

[`AccessPointRule`](https://edm115.github.io/miniproto/reference/telegram/types/results/access-point-rule.md)

## Relationships

- Result family: [`AccessPointRule`](https://edm115.github.io/miniproto/reference/telegram/types/results/access-point-rule.md)
- Accepted by: [`help.configSimple`](https://edm115.github.io/miniproto/reference/telegram/types/help/config-simple.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
