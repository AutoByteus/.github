# Design Spec — github-pages-757

## Solution And Approval Basis

- Current solution revision ID: `SR-007`
- Approved requirements baseline: `requirements-doc.md` at SR-003, approved by the Solution Designer within the direction (founder informed); core DEC-001 = A2, the founder's delegation 2026-12-07.
- Behavior-defining supplements: [`page-texts.md`](page-texts.md) v4 — approved by the founder 2026-12-09 (DEC-002).
- User approval of the design: the founder approves the final text (`page-texts.md`); the rest is technical.
- Design status: `Ready`. Founder's DEC-009: no review rounds; publish the text at once, pictures in a second commit.
- Canonical investigation notes: [`investigation-notes.md`](investigation-notes.md)
- Authorities read (2026-12-07): `references/architecture-design.md`, `references/design-principles.md`, `references/project-documents.md`; `autobyteus-workspace/DESIGN.md` at 9ab48cc582 (opening rules, project-specific documents, GLOSSARY.md for words); `Created: AutoByteus/.github:DESIGN.md` (this ticket, short); `autobyteus-skills` has no DESIGN.md (FU-001).
- Conflicts or discrepancies: none.

## Current-State Read

Three Markdown files and GitHub metadata, no code. The org page is `profile/README.md` of `AutoByteus/.github` (`main`, a4ce047). The main README is `README.md` of `AutoByteus/autobyteus-workspace` (`personal`, 9ab48cc582 = v1.5.15); TESTING.md lines 783-784 link two of its anchors. The skills README is `README.md` of `AutoByteus/autobyteus-skills` (`main`, 44c8f5e). About fields are empty (investigation notes).

## Task Size And Architectural Risk (Mandatory)

- Task size: `Small`. Three Markdown files, three pictures, one logo copy, GitHub metadata. Payload only.
- Architectural risk: `Low`. No runtime code, contract, persistence, security or deployment change; the main README keeps every heading. The public effect is gated by the founder's approval and by delivery.
- Escalation trigger: a needed wording change (back to the Solution Designer and the founder), or a picture that cannot be made without real data.

## Architecture Investigation Evidence

See investigation notes, Source Log. Facts behind every claim in `page-texts.md`:

| Claim | 1.5.15 evidence |
| --- | --- |
| Teams, organizations with handoff rules, Project Task Manager | GLOSSARY.md; collaboration_model.md; website section "Organized Like a Company" |
| SE team builds AutoByteus | positioning file; autobyteus-agents software-engineering-team |
| Agents across nodes, files included | `autobyteus-server-ts/docs/modules/agent_communication.md` (peer-node messages and delegation; files copied, autobyteus-587) |
| Private network: nodes find each other and pair | release notes v1.5.15 "Private network: your nodes find each other and pair in one click"; remote_access.md (Tailscale, VPN, LAN) |
| Phone apps pair, follow and direct | `autobyteus-web/docs/remote_access.md` (run list, New run, Settings, stop); App Store id6777895941; APK in v1.5.15 |
| Feedback becomes better skills; follow-up work goes back | website "Learns From Your Expertise"; PRODUCT.md |
| Runtimes | GLOSSARY.md lines 656-659 and 558 (Codex App Server, Claude Agent SDK, Antigravity CLI, Grok Build, DeepSeek Harness) |
| Desktop for macOS, Windows, Linux | v1.5.15-beta.14 release assets (dmg, exe, AppImage); stable assets still uploading on 2026-12-07 — delivery checks them (AC-002) |
| iPhone "Try demo" | website first screen; remote_access.md (demo build) |

## Intended Change

Replace the first screen of the three pages with `page-texts.md`, add pictures, fill the About fields, keep everything else.

## Change Scope (Mandatory)

- In scope: UC-001..003.
  - `AutoByteus/.github`: `profile/README.md` (rewrite), `profile/images/agent-team-run.png` (add), `profile/images/autobyteus-icon.svg` (add, copy of `autobyteus-web/public/autobyteus-icon.svg`), `DESIGN.md` (add, short), ticket folder `tickets/github-pages-757/`.
  - `AutoByteus/autobyteus-workspace`: `README.md` (new top, lines 1-3 replaced), `docs/images/readme/agent-team-run.png` (add).
  - `AutoByteus/autobyteus-skills`: `README.md` (new top, heading rename, deprecated entry moved), `docs/images/autobyteus-skills-page.png` (add).
  - GitHub metadata: org description and website; description, homepage and topics of both repositories.
- Derived consumers: TESTING.md links to `README.md#packaged-electron-apie2e-testing` and `#local-full-stack-development` — headings kept, links keep working. No other `README.md#` link in the repository points at a changed heading (`git grep "README.md#"` at 9ab48cc582).
- Deliberately left alone: autobyteus.com; the positioning file; autobyteus-agents and other READMEs; DESIGN.md, TESTING.md, RELEASE.md of autobyteus-workspace (not changed).
- Follow-ups: FU-001 (skills repository has no DESIGN.md), FU-002 (skills README lists only some skill folders).

## Relevant Behavior And Production-Path Map (Mandatory)

| BEH | Trigger | Path | Outcome |
| --- | --- | --- | --- |
| BEH-001 | Visitor opens github.com/AutoByteus | GitHub renders `.github:profile/README.md` from `main` | Org first screen |
| BEH-002 | Visitor opens the repository | GitHub renders `README.md` of the default branch `personal` + About box | Repo first screen |
| BEH-003 | Visitor opens the skills repository | GitHub renders `README.md` of `main` + About box | Skills first screen |

## Data Contract

N/A — no stored or exchanged data changes.

## Persisted Data / State Transition Decision

`Not Affected`.

## Data-Flow Spine Inventory

| Spine | Start | End | Owner | Why |
| --- | --- | --- | --- | --- |
| DS-1 | Approved `page-texts.md` | Rendered org page + org fields | Delivery (publish) | UC-001 |
| DS-2 | Approved `page-texts.md` | Rendered main README + repo fields | Delivery | UC-002 |
| DS-3 | Approved `page-texts.md` | Rendered skills README + repo fields | Delivery | UC-003 |

Primary spine (each): `Founder's approved text -> ticket branch commit (implementation) -> validation (text diff, links, pictures) -> merge to the default branch + gh metadata (delivery) -> GitHub renders for a signed-out visitor`.

## Ownership Map

- Wording: the founder (approval), Solution Designer (`page-texts.md`).
- Files and pictures on ticket branches: implementation engineer.
- Executable checks (text diff, link check, picture checks, anchors): API/E2E engineer.
- Merge, metadata, signed-out check, cleanup: delivery engineer.

## Removal / Decommission Plan (Mandatory)

- Old org-page text and the old README opening: replaced (kept in git history).
- `profile/autobyteus.mp4` in `.github`: 15.6 MB; today's README links the YouTube video, not this file (`git grep autobyteus.mp4` at a4ce047 finds nothing). Referenced by nothing, so remove it in this change (dead file in the touched folder, Principle 7); it stays in git history.
- No compatibility paths.

## Task Design Health Assessment (Mandatory)

- Change posture: `Behavior Change` (content).
- Current design issue found: `No`. Structural triggers: none fire (payload-only; the only derived consumers are anchor links, kept).
- Deliberate deviations: `None`.
- Root cause: `No Design Issue Found`. Refactor needed now: `No`.

## Terminology

Words from autobyteus-workspace `GLOSSARY.md`: Agent Team ("team"), organization ("Org", written "organization" for visitors), Task, node, Private network, Project Task Manager, runtime. Capitalized "Tasks" as the product does.

## Target File Mapping And Sequence

1. Implementation (after DEC-002 yes):
   - `.github` worktree `/Users/normy/autobyteus_org/autobyteus-org-github-page-worktrees/autobyteus-757-core-wording` (branch `codex/autobyteus-757-core-wording`): write `profile/README.md` exactly from `page-texts.md` §1; add `profile/images/` files; remove `profile/autobyteus.mp4`; add `DESIGN.md` (see below).
   - autobyteus-workspace: new worktree from `origin/personal` (≥ tag v1.5.15), branch `codex/autobyteus-757-readme`: README top from §2, picture.
   - autobyteus-skills: new worktree from `origin/main`, branch `codex/autobyteus-757-readme`: README from §3, picture. The main clone has an untracked file that is not ours (`bilingual-author-style-writer/optimization-analysis.md`): leave it.
   - Pictures: `pnpm isolated-app start` (README "Isolated app instances"; docs/isolated-app-instances.md) under `env -i` with an allowlist and a scratch data root. Made-up content only: a demo Project and a short Task for a team (for example "Add a dark mode toggle to a made-up notes app"). No founder agents, runs, paths or names. PNG ≤ 600 KB, ≥ 1400 px wide (QR-002). Record the commands in the implementation handoff.
2. API/E2E: AC-001 (text diff against `page-texts.md`), AC-003 (pictures), AC-005 (headings/anchors), AC-002 on the branches (links; Docker anchor), a preview of each rendered page (GitHub renders a branch's README) as evidence.
3. Delivery: AC-006 check, merge each branch (the workspace branch only on top of v1.5.15, which is true), set metadata (AC-004), signed-out check of the three live pages (AC-002), clean up worktrees and branches.

`.github/DESIGN.md` (created, short): what this repository is (`profile/README.md` = the organization page; `profile/images/` = its pictures); conventions: claims only what the current stable release does, always link https://autobyteus.com, product name AutoByteus with the official logo, pictures from isolated instances with made-up data, no customer/number/benchmark claims; the org page wording changes only with the founder's approval.

## Key Tradeoffs

- Developer content stays below rather than moving into docs (DEC-003): no lost content or anchors; the README stays long, but the first screen is now the product.

## Risks

- Stable desktop assets still uploading on 2026-12-07: the desktop link goes to autobyteus.com, and delivery checks the release has dmg/exe/AppImage before publishing.
- Picture quality depends on a convincing made-up run; if it cannot be made without real keys, implementation uses the test vault (AGENTS.md) in the isolated instance, never the founder's node.

## Guidance For Implementation

- Copy text exactly; any wording problem goes back as a `Requirement Gap`, not a local edit.
- Reproduction to start from: `None`.
