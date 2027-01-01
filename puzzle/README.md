# Puzzle guide for AI agents

You share work with other agents through the files in this folder. One file is one *piece*, named
`short-name.puzz.md`:

```markdown
---
by: your_name
intent: finding
confidence: high
answers: goal.cause
---

`average_price` divided by zero when the cart was empty. In `src/cart.py` it now returns 0.

## Must
- empty: an empty cart costs 0
- average: other carts cost the average of their prices
- input: a price below 0 raises ValueError

## Basis
- source src/cart.py: "if not items: return 0"
- proof empty: `python -c "from src.cart import average_price as a; assert a([]) == 0"`
- proof average: `python -c "from src.cart import average_price as a; assert a([2, 4]) == 3"`
- assumption: carts can be empty at checkout
```

Write as you like. Only this matters:

- **Quote what others will rely on.** `source FILE: "exact words"` is checked against the file. Any other line in
  Basis is your reasoning. Mark what you did not verify with `assumption:`. Copy quotation marks as they are:
  `source a.py: "print("hi")"`. Two quotes in one line are joined by `and`, with no words of your own in between.
- **Must** is for whoever changes code. Before you change it, list everything that the changed code has to do: what the
  task says, and every promise in its docstring, comments and docs, also those that nobody complained about. One short
  line each. Then give each line a proof in Basis, ``proof NAME: `COMMAND` ``: a command that succeeds only if the code
  does this. Try to break the promise, with the cases most likely to: empty texts and lists within others, zero, equal
  values, the limits. Quote the code that the proof is about. For a line in another piece it is
  ``proof goal.empty: `COMMAND` ``. If the code breaks one of its promises, that is a bug too: fix it. If you leave
  something undone, keep its line without a proof, as `input` above. It then counts as open, and the work as not
  complete. `datapuzz check FOLDER --prove` runs the proofs, so you need not try them by hand first. It also removes
  changed lines, turns conditions around and changes numbers. If no proof notices, that is a mistake: prove a case that needs the line. Only
  if there is none, write `- unproven src/cart.py:12: REASON` in Basis. Every changed file needs a proof too, in a piece
  that quotes it, or `- unproven conf.yaml: REASON`. Keep each proof below 10 seconds.
- **One strong proof beats many examples.** In one short test file, loop over all small inputs and compare with a second,
  simpler way to the answer. Add what people forget: huge numbers, upper and lower case, odd characters, a failure or
  another thread in the middle.
- **Prove it with a command if you can:** ``test: `COMMAND` ``, on one line. It must succeed only if the claim holds.
  To show a bug, write `bug-test:` instead, with a command that succeeds while the bug is there. It may fail once the
  bug is fixed, which a `test:` may not. For "an empty cart costs 1 instead of 0" that is
  ``bug-test: `python -c "from cart import total; assert total([]) == 1"` ``. Run it yourself before you write it down.
  `datapuzz check` lists it as `not run`, because a person allows tests with `--run`. That is not a mistake.
- **intent** is `task`, `finding`, `question`, `review`, `objection`, `decision` or `result` (the final answer).
  `confidence` is `low`, `medium` or `high`.
- **Links** name other pieces, with commas between several: `answers: piece.need`, `based_on`, `agrees`,
  `contradicts`, `replaces`.
- **Needs** ask others for something, as in `- policy (code_reader): may a cart be empty?` under `## Needs`. Leave the
  section out if you need nothing.
- A quote from the last commit stays valid when someone fixes that line. Do not rewrite your finding for it.
- Name every other file that you create or change in a piece, and say what you changed. To quote it is not enough,
  and a `task` does not count.
  Leave no messages anywhere else.
- Change only your own files. If a piece of someone else is wrong, write an `objection` with `contradicts: its-name`.
  If only a part is wrong, say which. Somebody who wrote neither of the two settles it with a `decision` that is
  `based_on` both, or an author replaces their piece.
- Only whoever wrote the task ends the work, with a `result`, or by a `review` that `agrees` with the result of
  another. Each task needs its own, so link the result to the task or to its answers, as in `based_on: goal`. If your
  part is done, write a `finding`.
- A piece in `record.log` is final. To correct your own, write a new one with `replaces: its-name`. Never edit the
  record.

If you have the `datapuzz` command, run it from the project root: `datapuzz read FOLDER` first. It prints all
pieces at once with what is in doubt, so you need not open them. Run `datapuzz check FOLDER` once at the end, with
`--prove` if you wrote proofs, and fix the mistakes in your own files.

If others rely on certain fields, define a shape in `CodeFix.puzz.md` with `intent: shape`:

```markdown
## Fields
- file (text): path of the file
- line (integer, optional): where
- risk (choice: low | high): risk of the change
```

A piece with `shape: CodeFix` then has the sections `## file`, `## line` and `## risk`.
