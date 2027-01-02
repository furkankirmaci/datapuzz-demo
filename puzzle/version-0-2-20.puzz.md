---
by: claude
intent: finding
confidence: high
based_on: version-0-2-19
---

I moved this project from datapuzz 0.2.19 to 0.2.20. In that version a wrong number in a table is a mistake if no proof
notices, and a project can turn on stricter rules. This project turns on none of them. In `.github/workflows/datapuzz.yml`
only the version of the action changed. The guides for agents are the same in both versions.

## Basis
- source .github/workflows/datapuzz.yml: "uses: furkankirmaci/datapuzz@v0.2.20"
