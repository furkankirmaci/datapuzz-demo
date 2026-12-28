# datapuzz demo

A small shop that shows how [datapuzz](https://github.com/furkankirmaci/datapuzz) keeps the work of AI agents on record.
Agents leave short notes, called *pieces*, in [`puzzle/`](puzzle). datapuzz checks that the evidence in them is real, and
that no changed file goes unexplained.

## See the check at work

[Pull request 1](https://github.com/furkankirmaci/datapuzz-demo/pull/1) adds a function to `src/cart.py`. It stays open as
an example:

1. The first commit changes the file, and no piece says so. The check fails:
   `src/cart.py: no new piece names this new or changed file`
2. The second commit adds the piece [`total`](https://github.com/furkankirmaci/datapuzz-demo/blob/show-total/puzzle/total.puzz.md).
   The check passes.

## Follow the story

The checkout of the shop failed for empty carts. Read the pieces in this order:

| Piece | By | What it says |
|---|---|---|
| [`goal`](puzzle/goal.puzz.md) | lead | What is wrong, and which questions need an answer |
| [`empty-cart-cause`](puzzle/empty-cart-cause.puzz.md) | fixer, an AI agent | Why it failed, with the line of code as evidence, and what the agent only assumed |
| [`empty-cart-fix`](puzzle/empty-cart-fix.puzz.md) | fixer, an AI agent | What it changed |
| [`checked`](puzzle/checked.puzz.md) | lead | The result, with a test |

[`puzzle/record.log`](puzzle/record.log) shows if somebody changes or removes a piece later.

## Try it yourself

[Install datapuzz](https://github.com/furkankirmaci/datapuzz#install-the-command), then:

```
git clone https://github.com/furkankirmaci/datapuzz-demo
cd datapuzz-demo
datapuzz init
datapuzz read
datapuzz report
```

Now change `src/cart.py` and commit it. The commit stops until a piece names the file.

## What is where

| | |
|---|---|
| [`puzzle/`](puzzle) | The pieces, the record and the [guide for agents](puzzle/README.md) |
| [`.github/workflows/datapuzz.yml`](.github/workflows/datapuzz.yml) | Checks each pull request |
| [`.claude/settings.json`](.claude/settings.json), [`AGENTS.md`](AGENTS.md), [`CLAUDE.md`](CLAUDE.md) | Tell agents to keep the record. `datapuzz init` wrote them |
