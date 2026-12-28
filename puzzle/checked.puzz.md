---
by: lead
intent: result
confidence: medium
based_on: empty-cart-cause, empty-cart-fix
---

An empty cart made `average_price` divide by zero. It now returns 0.

## Basis
- test: `python -c "from src.cart import average_price as a; assert a([]) == 0 and a([2, 4]) == 3"`
- assumption: this was the cause of the HTTP 500, because this sample has no checkout code
