<!-- datapuzz -->
## Shared record

If you change files, record it in one new file, `puzzle/SHORT-NAME.puzz.md`. Here is all you need for that, so do not look
around in `puzzle/` or for the program:

```markdown
---
by: YOUR_NAME
intent: finding
confidence: high
---

`average` in `src/cart.py` divided by zero for an empty cart. Now it returns 0.

## Must
- empty: an empty cart costs 0
- average: other carts cost the average of their prices
- input: a price below 0 raises ValueError

## Basis
- source src/cart.py: "if not items: return 0"
- proof empty: `python -c "from src.cart import average as a; assert a([]) == 0"`
- proof average: `python -c "from src.cart import average as a; assert a([2, 4]) == 3"`
```

- The text says what you changed, and names every file that you created, changed or deleted.
- `Must` lists what the changed code has to do: the task, and every promise in its docstring, comments and docs, also those
  that nobody complained about. Keep them all. What you leave undone stays there without a proof, as `input` here.
- Each proof is a command on one line that fails if the code breaks that promise. Choose the case that is most likely to
  break it: something empty inside something else, zero, equal values, a limit. Better still, loop over all small inputs
  and compare with a second, simpler way to the answer.
- `source` quotes the code word for word.

The proofs are your tests, so do not try the same by hand before. Run them all with one command from the top folder, and
correct what it calls a mistake: `datapuzz check puzzle --strict --prove`

Only to ask, answer, review or object to other agents, read `puzzle/README.md`.
