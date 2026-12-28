---
by: lead
intent: finding
confidence: high
---

I added `total` to `src/cart.py`. It adds up the prices, and is 0 for an empty cart.

## Basis
- source src/cart.py: "return sum(items)"
- test: `python -c "from src.cart import total; assert total([]) == 0 and total([2, 4]) == 6"`
