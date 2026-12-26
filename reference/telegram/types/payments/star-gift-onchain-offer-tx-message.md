# payments.starGiftOnchainOfferTxMessage

Source: https://edm115.github.io/miniproto/reference/telegram/types/payments/star-gift-onchain-offer-tx-message/

## Signature

```tl
payments.starGiftOnchainOfferTxMessage#889c8615 flags:# destination:string value:long mode:int body:bytes init_state:flags.0?payments.StarGiftOnchainOfferTxInitState = payments.StarGiftOnchainOfferTxMessage;
```

## Result type

`payments.StarGiftOnchainOfferTxMessage`

## Parameters

| Name | Type | Flag | Default | Description |
| --- | --- | --- | --- | --- |
| flags | # | flag word | — |  |
| destination | string | — | — |  |
| value | long | — | — |  |
| mode | int | — | — |  |
| body | bytes | — | — |  |
| init_state | flags.0?payments.StarGiftOnchainOfferTxInitState | flags.0 | — |  |

## Flags

| Parameter | Bit | Meaning |
| --- | ---: | --- |
| init_state | 0 | Controlled by `flags`; present when this bit is set. |

## Python binding

```python
from miniproto.raw.types import PaymentsStarGiftOnchainOfferTxMessage
```

Public access: `miniproto.raw.types.PaymentsStarGiftOnchainOfferTxMessage`.

## Result family

[`payments.StarGiftOnchainOfferTxMessage`](https://edm115.github.io/miniproto/reference/telegram/types/results/payments-star-gift-onchain-offer-tx-message.md)

## Relationships

- Result family: [`payments.StarGiftOnchainOfferTxMessage`](https://edm115.github.io/miniproto/reference/telegram/types/results/payments-star-gift-onchain-offer-tx-message.md)
- Accepted by: [`payments.starGiftOnchainFixedSalePayload`](https://edm115.github.io/miniproto/reference/telegram/types/payments/star-gift-onchain-fixed-sale-payload.md), [`payments.starGiftOnchainOfferTx`](https://edm115.github.io/miniproto/reference/telegram/types/payments/star-gift-onchain-offer-tx.md)

[Schema sources](https://edm115.github.io/miniproto/reference/telegram.md#provenance)
