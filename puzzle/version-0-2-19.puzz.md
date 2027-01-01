---
by: claude
intent: finding
confidence: high
based_on: version-0-2-18
---

I moved this project from datapuzz 0.2.18 to 0.2.19. That version finds more code that no proof looks at, such as numbers,
decorators and errors that are swallowed. In `.github/workflows/datapuzz.yml` only the version of the action changed.
`puzzle/README.md` has the text that `datapuzz init` writes in that version.

## Basis
- source .github/workflows/datapuzz.yml: "uses: furkankirmaci/datapuzz@v0.2.19"
- source puzzle/README.md: "turns conditions around and changes numbers"
