---
by: claude
intent: finding
confidence: high
based_on: version-0-2-16
---

I moved this project from datapuzz 0.2.16 to 0.2.17. `.github/workflows/datapuzz.yml` now also runs the proofs of the pieces,
with `prove: true`. These are commands from the pull request, so the job no longer leaves the token of the checkout on the
disk. `puzzle/README.md` and `AGENTS.md` have the texts that `datapuzz init` writes in that version.

## Basis
- source .github/workflows/datapuzz.yml: "uses: furkankirmaci/datapuzz@v0.2.17"
- source .github/workflows/datapuzz.yml: "prove: true"
- source .github/workflows/datapuzz.yml: "persist-credentials: false"
- source puzzle/README.md: "Every changed file needs a proof too"
- source AGENTS.md: "loop over all small inputs"
