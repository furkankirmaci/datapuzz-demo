---
by: lead
intent: decision
confidence: high
---

I rewrote `README.md` as a tour of this project. In `.github/workflows/datapuzz.yml` I moved `actions/checkout` to v7,
because GitHub no longer supports the Node.js version of v4.

## Basis
- source README.md: "Read the pieces in this order"
- source .github/workflows/datapuzz.yml: "uses: actions/checkout@v7"
