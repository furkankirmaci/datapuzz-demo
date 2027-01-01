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

`average_price` divides by zero when the cart is empty.

## Basis
- source src/cart.py: "return total / len(items)"
- an empty cart makes `len(items)` zero
- assumption: carts can be empty at checkout

## Needs
- policy (code_reader): should an empty cart be accepted?
```

Write as you like. Only this matters:

- **Quote what others will rely on.** `source FILE: "exact words"` is checked against the file. Any other line in
  Basis is your reasoning. Mark what you did not verify with `assumption:`. Copy quotation marks as they are:
  `source a.py: "print("hi")"`. Two quotes in one line are joined by `and`, with no words of your own in between.
- **Prove it with a command if you can:** ``test: `COMMAND` ``, on one line. It must succeed only if the claim holds.
  To show a bug, write `bug-test:` instead, with a command that succeeds while the bug is there. It may fail once the
  bug is fixed, which a `test:` may not. For "an empty cart costs 1 instead of 0" that is
  ``bug-test: `python -c "from cart import total; assert total([]) == 1"` ``. Run it yourself before you write it down.
  `datapuzz check` lists it as `not run`, because a person allows tests with `--run`. That is not a mistake.
- **intent** is `task`, `finding`, `question`, `review`, `objection`, `decision` or `result` (the final answer).
  `confidence` is `low`, `medium` or `high`.
- **Links** name other pieces, with commas between several: `answers: piece.need`, `based_on`, `agrees`,
  `contradicts`, `replaces`.
- **Needs** ask others for something. Leave the section out if you need nothing.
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
pieces at once with what is in doubt, so you need not open them. Run `datapuzz check FOLDER` once at the end, and
fix the mistakes in your own files.

If others rely on certain fields, define a shape in `CodeFix.puzz.md` with `intent: shape`:

```markdown
## Fields
- file (text): path of the file
- line (integer, optional): where
- risk (choice: low | high): risk of the change
```

A piece with `shape: CodeFix` then has the sections `## file`, `## line` and `## risk`.
