# App Studio decisions

The durable agreement between learner and AI. Update only agreed decisions and
actual evidence; pending is a valid state. Keep explanations/help in
[LEARNING.md](LEARNING.md), not a second copy here.

## Current stage

- **Current feature:** APP-002.
- **Status:** APP-002 implementation, checks, learner inspection, and evidence review are complete.
- **Next step:** Commit the approved feature branch and open its pull request.
- **Implementation marker:** `studio.json` records `implemented_through: 2`.

This repository owns application code. Server/proxy changes and production
deployment are outside these three local-development lessons. Prepared helpers
are reusable foundations, not evidence that unfinished routes are implemented.

## APP-001 · Branded homepage

**Scope:** make the neutral FastAPI homepage express one chosen identity with
a simple original SVG mark, coherent copy, navigation and shared style tokens.
Keep account actions honest about their unfinished state.

| Decision | Agreement |
|---|---|
| Visitor and concrete use situation | People with an app idea who do not know what to build first; they start with a blank app and add features one at a time as their idea grows. |
| Reused IS117 brand, or name / promise / primary archetype | IdeaPath — “Turn your app idea into a clear first build.” — Guide. |
| One visible choice and visitor benefit | A step-by-step, calm Guide style helps visitors identify a first build and makes starting less confusing. |
| Own issue / branch / PR | [Issue #1](https://github.com/jyb4/app-studio/issues/1) · `codex/app-001-branded-homepage` · [Merged PR #2](https://github.com/jyb4/app-studio/pull/2). |

**Keep when:** the agreed identity is visible and usable at desktop/narrow widths;
full foundation + APP-001 checks pass; AI review and the learner's actual check
interpretation/browser observation/keep reason are recorded; reviewed evidence
and verified GitHub state are linked below.

## APP-002 · Signup, login and logout

**Scope:** add browser forms and REST behavior for member signup, login, a private
dashboard and logout backed by SQLite. Reuse the prepared password/JWT/CSRF/session
helpers; keep data local. New accounts cannot choose their role.

| Decision | Agreement |
|---|---|
| Expected public/private behavior and account flow | Visitors can sign up, log in, and log out. Anonymous dashboard/API requests are rejected; signed-in members get a private dashboard that simply welcomes them. |
| Valid and rejected cases to demonstrate | Valid signup/login returns safe user details; unauthenticated `/api/me`, wrong credentials, invalid/duplicate signup, and missing CSRF are rejected. |
| Own issue / branch / PR | [Issue #3](https://github.com/jyb4/app-studio/issues/3) · `codex/app-002-member-accounts` · PR pending. |

**Keep when:** the agreed forms/API work; duplicate/invalid signup and wrong
credentials are rejected; passwords are hashed; authentication uses validated,
expiring JWTs with protected cookies and CSRF; private requests require a live
session and logout revokes it. Full cumulative checks, AI review, actual learner
contributions and GitHub state are recorded. This is not a production-security certification.

## APP-003 · Server-enforced roles

**Scope:** enforce a small member/admin boundary in the API and browser. Assign
roles only through the trusted local terminal command; use current server-side
permissions, including for an existing session after a role change.

| Visitor | Homepage | Member area | Admin area/API |
|---|---|---|---|
| Anonymous | Allowed | Login required | Login required |
| Member | Allowed | Allowed | Forbidden |
| Admin | Allowed | Allowed | Allowed |

| Decision | Agreement |
|---|---|
| Intended admin-only result | Pending |
| Actual allowed/denied request evidence | Pending |
| Own issue / branch / PR | Pending |

**Keep when:** a direct request cannot bypass the role boundary, role changes
take effect as specified, new signup remains member-only, and full cumulative
checks plus AI review pass. Link the learner's actual interpretation/observation,
reviewed record and verified GitHub result. Hidden navigation alone is insufficient.

## Evidence

Link actual files/checks and the student's own issues/PRs. No fabricated URLs,
customer research or claims that a timestamp proves learning.

| Feature | Files / own issue / PR | Actual checks and learner observations | Kept / GitHub state |
|---|---|---|---|
| APP-001 | `app/brand.json`, `app/static/logo.svg`, `app/templates/home.html` · [Issue #1](https://github.com/jyb4/app-studio/issues/1) · [Merged PR #2](https://github.com/jyb4/app-studio/pull/2) | Full check passed: foundation 96 passed; APP-001 contract 2 passed; real Chromium journeys 2 passed. Learner observed that the next-step button gives clear direction. | Merged; issue #1 closed; 2 latest CI checks passed |
| APP-002 | `app/features/accounts.py`, `app/templates/signup.html`, `app/templates/login.html`, `app/templates/dashboard.html` · [Issue #3](https://github.com/jyb4/app-studio/issues/3) | Full check passed: foundation 96 passed; APP-002 contract 14 passed; real Chromium journeys 2 passed. Learner observed that dashboard access redirects to login after logout. | Branch in progress; PR pending |
| APP-003 | Pending | Unfinished; explicit contracts not yet passed | Pending |

The instructor's reference branches show possible implementations. They do not
establish this repository's completion or the learner's own reasoning.
