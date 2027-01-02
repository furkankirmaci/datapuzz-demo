---
by: claude
intent: finding
confidence: high
based_on: version-0-2-20
---

I moved this project from datapuzz 0.2.20 to 0.2.21. That version also finds code that is dangerous almost every time, such as
a query put together from text. In `.github/workflows/datapuzz.yml` only the version of the action changed. The guides for
agents are the same in both versions.

## Basis
- source .github/workflows/datapuzz.yml: "uses: furkankirmaci/datapuzz@v0.2.21"
