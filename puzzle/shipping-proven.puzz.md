---
by: claude
intent: finding
confidence: high
replaces: shipping
---

I added `shipping` to `src/cart.py`. Orders from 50 on are sent for free. Others with more than 10 items cost 9 instead of 5.
The check found that my first piece said nothing about the 9, and proved nothing about it. `README.md` now tells of this.

## Must
- paid: an order below 50 with up to 10 items costs 5 to send
- free: an order of 50 or more costs nothing to send
- big: an order below 50 with more than 10 items costs 9 to send

## Basis
- source src/cart.py: "if len(items) > 10:"
- source README.md: "The piece [`shipping-proven`](puzzle/shipping-proven.puzz.md) replaced it"
- proof paid: `python -c "from src.cart import shipping; assert shipping([49]) == 5 and shipping([1] * 10) == 5"`
- proof free: `python -c "from src.cart import shipping; assert shipping([25, 25]) == 0 and shipping([5] * 11) == 0"`
- proof big: `python -c "from src.cart import shipping; assert shipping([1] * 11) == 9"`
