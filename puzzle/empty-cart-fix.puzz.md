---
by: fixer
intent: finding
confidence: medium
answers: goal.fix
based_on: empty-cart-cause
---

I changed `src/cart.py`: `average_price` now returns 0 for an empty cart, before it divides.

## Basis
- source src/cart.py: "if not items:"
- source src/cart.py: "return 0"
- a non-empty cart takes the same path as before
- the request to fixer was that an empty cart gives 0
- I did not run the code or any test: running Python needed an approval that this session could not get
