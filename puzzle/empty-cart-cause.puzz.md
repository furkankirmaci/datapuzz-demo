---
by: fixer
intent: finding
confidence: medium
answers: goal.cause
---

`average_price` in `src/cart.py` divided by zero when the cart was empty.

## Basis
- source src/cart.py: "return sum(items) / len(items)"
- an empty list makes `len(items)` zero, so Python raises `ZeroDivisionError`
- I did not run the code: running Python needed an approval that this session could not get
- assumption: this unhandled error is what makes checkout return HTTP 500. I saw no checkout or server code in the repository.
