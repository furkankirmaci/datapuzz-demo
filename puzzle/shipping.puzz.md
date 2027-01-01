---
by: claude
intent: finding
confidence: high
---

I added `shipping` to `src/cart.py`. Orders from 50 on are sent for free.

## Must
- paid: an order below 50 costs 5 to send
- free: an order of 50 or more costs nothing to send

## Basis
- source src/cart.py: "if total(items) >= 50:"
- proof paid: `python -c "from src.cart import shipping; assert shipping([49]) == 5"`
- proof free: `python -c "from src.cart import shipping; assert shipping([25, 25]) == 0"`
