---
by: claude
intent: finding
confidence: high
based_on: version-0-2-17
---

I moved this project from datapuzz 0.2.17 to 0.2.18. That version also tries changed lines whose text stands elsewhere in the
file, such as `return 0`. In `.github/workflows/datapuzz.yml` only the version of the action changed. The guides for agents
are the same in both versions.

## Basis
- source .github/workflows/datapuzz.yml: "uses: furkankirmaci/datapuzz@v0.2.18"
