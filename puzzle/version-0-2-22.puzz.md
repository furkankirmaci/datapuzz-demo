---
by: claude
intent: finding
confidence: high
based_on: version-0-2-21
---

I moved this project from datapuzz 0.2.21 to 0.2.22. That version accepts a value in a page that was escaped in a line before,
and finds a file name from a request inside of another call. In `.github/workflows/datapuzz.yml` only the version of the action
changed. The guides for agents are the same in both versions.

## Basis
- source .github/workflows/datapuzz.yml: "uses: furkankirmaci/datapuzz@v0.2.22"
