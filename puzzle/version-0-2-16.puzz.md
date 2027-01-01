---
by: claude
intent: finding
confidence: high
based_on: newer-check, newer-guide
---

I moved this project from datapuzz 0.2.15 to 0.2.16, which closes security holes. In `.github/workflows/datapuzz.yml` only
the version of the action changed. `puzzle/README.md`, `AGENTS.md` and `CLAUDE.md` now have the texts that `datapuzz init`
writes in that version. They tell agents to list what a change has to do, and to prove each line.

## Basis
- source .github/workflows/datapuzz.yml: "uses: furkankirmaci/datapuzz@v0.2.16"
- source puzzle/README.md: "- **Must** is for whoever changes code."
- source AGENTS.md: "`datapuzz check puzzle --strict --prove`"
- source CLAUDE.md: "If you were not told, read `AGENTS.md`."
