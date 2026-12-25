# Research credit and verification record

**Project author and research direction** — soyo-seoul.
The project owner selected the research direction, requested independent
replication and set the scope of this release.

**Contribution of this package** — the planar minimum-order argument,
an explicit order-ten witness with direct proof, the finite lower-bound
check, and reusable integer certificates. The general curvature criterion,
local obstruction and graph catalogue are prior work cited in [the note](PROOF.md).
This release makes no claim to the first discovery of the witness or the
minimum and does not classify all planar RN graphs.

**AI assistance** — Codex developed the computational argument, produced
the tree archive and checker, ran the replications, and drafted the note.
Gemini Neon High and Claude Opus 5.6 High each received the same statement,
witness and data format without the other review. Each independently
derived an upper-bound argument and wrote a checker. Codex ran those
checkers locally. They share the same data and theorem assumptions.
These are AI-assisted checks, without external human peer review.

**Audit trail** — the Claude checker initially expected 16 edges even for
an auxiliary subdivided K5. This was corrected to 14 for that comparison
only. The planar witness has 16 edges. The Gemini checker used subset
dynamic programming for Hamiltonicity. Both checks matched every row
of the order table. The lower bound uses the full enumeration, avoiding
any assumption that all obstructions have the same local form.

A separate nauty enumeration matched all 78,632 canonical labels, including
71,885 at order nine. The catalogue and this enumeration may share underlying
software. The verifier was also tested from an empty data cache. Rebuilding
reproduced every stored tree list on CPython 3.13.14.

**Certificate SHA-256**

    11f5344d7a0e7331516b819b79f95d3ee8a077e9d15b7fa95d1d49e86d148001
