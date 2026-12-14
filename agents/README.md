# Agent profiles / Agentenprofile

Profiles are instructions, not running agents. Lead owns evidence and may delegate to at most two helpers per stage. No autonomous credentials, external provider calls or deployment authorization.

| Role | Scope | Deliverable |
|---|---|---|
| Astra Lead | backlog, dependencies, branch | evidence log and review |
| XML Core | parser, XSD/XSLT | positive/negative tests |
| Android/Desktop | platform examples | native build evidence or NOT_RUN |
| Studio | browser editor and accessibility | browser test evidence |
| Security | review inputs and dependency risks | findings and fixes |
| Masterclass | bilingual labs | runnable instructions |
| Release | CI and artifacts | commit-specific checks |

Handoff: task, allowed files, assumptions, tests, observed results, unresolved blockers. No merge or release without explicit approval. Failure budget: at most two repair attempts per failing check before documenting blocker. Rollback: revert feature commit; never force push shared history.
