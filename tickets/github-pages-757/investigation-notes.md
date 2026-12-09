# Investigation Notes

## Investigation Meta

- Package identifier: `github-pages-757`
- Request / ticket: autobyteus-757 (Project `project_a1377344-25db-482a-97cc-ecfdb0fb495a`)
- Workspace root: `/Users/normy/autobyteus_org/autobyteus-org-github-page-worktrees/autobyteus-757-core-wording` (the organization page's own project, `AutoByteus/.github`)
- Repository mode: `Git`; three public repositories are touched: `AutoByteus/.github` (ticket home), `AutoByteus/autobyteus-workspace` (README only), `AutoByteus/autobyteus-skills` (README only)
- Task worktree / branch: `/Users/normy/autobyteus_org/autobyteus-org-github-page-worktrees/autobyteus-757-core-wording`, `codex/autobyteus-757-core-wording`
- Resolved base remote / branch / revision: `AutoByteus/.github` `origin/main` at `a4ce047`. For the product README later: `origin/personal` at `9ab48cc582` (= tag `v1.5.15`)
- Finalization target remote / branch: `.github` `main`; `autobyteus-skills` `main`; `autobyteus-workspace` `personal` (README branch created only after the founder approves the text, merged only after the v1.5.15 release)
- Bootstrap result: 2026-12-07 first created a worktree in the product repository; the founder asked why, and pointed to the organization page's own project. Moved the ticket here the same day; the product worktree and its branch were removed (nothing committed).
- Bootstrap blocker: None
- Current solution revision ID: `SR-001`
- Authorities read (requirements reading gate; file and date): `references/requirements-engineering.md`, `references/ticket-scope.md`, `references/finding-the-cause.md`, `references/handoff.md` (2026-12-07)
- Investigation status: requirements phase; core wording waits on the founder (DEC-001)

## Initial Request And Clarifications

- Original request: the founder, 2026-12-07: "i feel like we need to update the github profile page texts now what do oyu think?"; to the PM's proposal: "yesss, because now it does not hit the core anymore or?"
- Task direction (PM): start from the approved positioning, his newer wording overrides it; show him two or three headline + first-lines options with one recommendation first; three pages plus description/website/topics; first screen = what it is, what you get, a picture, how to get it; developer content kept; only stable 1.5.15 facts; no customer/number/benchmark claims; screenshots from an isolated instance or demo data; nothing public before his approval; publish after v1.5.15 is released (autobyteus-756); not autobyteus.com.

## Source Log

| Date | Source Type | Exact Source / Command / Query | Why Consulted | Relevant Finding | Follow-Up |
| --- | --- | --- | --- | --- | --- |
| 2026-12-07 | Doc | `autobyteus-marketing-workspace/marketing-style/positioning/autobyteus.md` (last commit 5e96853, 2026-10-12) | Approved positioning | Main use case: agent teams for end-to-end workflows; clearest example: software engineering team that builds AutoByteus; always link https://autobyteus.com; no customer/benchmark claims | Older than the founder's website wording |
| 2026-12-07 | Code | `autobyteus-com-workspace/app/pages/index.vue` lines 12-14, 124-134 (last change 84a4b8c, 2026-12-06) | His newest public wording | Headline "Human-Guided, Self-Improving Agent Team Orchestration Platform"; tagline "Local-first, evaluation-driven agent teams that learn from your expertise. You guide the work; your feedback becomes better skills and the next task." | Founder decisions 2026-10-22 and 2026-11-19 (memory search: PM journal, website SD journal) |
| 2026-12-07 | Web | `curl https://autobyteus.com/` | Live first screen | Same headline; download for Windows / iPhone-iPad; "The iPhone and iPad app is your window to your own AutoByteus desktop app or server node … Try demo"; sections: Organized Like a Company, Learns From Your Expertise, Mixed Runtime Support (AutoByteus, Codex App Server, Claude Agent SDK, Antigravity CLI, Grok Build, DeepSeek Harness), Many Nodes on Your Private Network | Facts to reuse only where 1.5.15 has them |
| 2026-12-07 | Doc | `autobyteus-investor-applications/PRODUCT.md` (checked vs 1.5.7, 2026-10-20) | Positioning by audience | One line "Self-improving AI agent teams for every department"; for developers, "orchestration" is fine as a description; never "fully autonomous", "a person guides the loops today" | Investor-facing; older than the website wording |
| 2026-12-07 | Command | `gh api repos/AutoByteus/.github/contents/profile/README.md` | Org page today | "An open-source, local-first workspace for AI agents, teams, and organizations", feature bullets, YouTube demo (_z7Scq7XDmc), links to workspace/agents/skills; no website or download link | Local clone `/Users/normy/autobyteus_org/autobyteus-org-github-page` (main, a4ce047) |
| 2026-12-07 | Command | `gh api orgs/AutoByteus` | Org fields | description "", blog null, location Germany | |
| 2026-12-07 | Command | `gh api repos/AutoByteus/{autobyteus-workspace,autobyteus-skills}` | Repo fields | Both: description null, homepage null, topics []; workspace 14 stars default branch `personal`; skills 35 stars default branch `main` | |
| 2026-12-07 | Doc | `README.md` at 9ab48cc582 (584 lines) | Main README today | Starts "Monorepo workspace for the AutoByteus TypeScript platform"; sections: projects, collaboration model, setup, custom apps, phone access, memory sync, Docker launcher (line 113), isolated instances, packaged E2E, local dev, Codex runtime, sandbox overrides, Termux, release workflow, license | All developer content must survive (move below or into docs) |
| 2026-12-07 | Command | `gh api repos/AutoByteus/autobyteus-skills/readme` | Skills README today | "reusable Codex skills used across AutoByteus projects"; first entry is the deprecated Software Engineering Workflow Skill; no link to the product | |
| 2026-12-07 | Command | `git ls-remote --tags origin 'v1.5.15*'`; `gh release list` | Release state | Tag `v1.5.15` exists (commit 9ab48cc582 = origin/personal head); no GitHub release `v1.5.15` published yet (latest: v1.5.15-beta.14 prerelease) | Publish gate: autobyteus-756 |
| 2026-12-07 | Command | `gh release view v1.5.15-beta.14 --json assets` | What a release ships | macOS arm64/x64 dmg+zip, Windows exe, Linux x64/arm64 AppImage, Android `AutoByteus_personal_android-*-release.apk`, server tarballs | Download links will point at the stable release |

## Relevant Existing Behavior And Supported Product Paths

| Behavior ID | Kind | Supported Trigger Or Governing Contract | Current Supported Product Behavior Path / Lifecycle | Current Outcome / Invariants | Evidence | Confidence / Unknown |
| --- | --- | --- | --- | --- | --- | --- |
| BEH-001 | User | A visitor opens github.com/AutoByteus | Sees profile/README.md of AutoByteus/.github | "workspace for AI agents, teams, and organizations"; no website or download; no phone apps | org README fetch | High |
| BEH-002 | User | A visitor opens github.com/AutoByteus/autobyteus-workspace | Sees README.md of `personal` and the About box | "Monorepo workspace …"; empty About (no description, website, topics) | README, repo API | High |
| BEH-003 | User | A visitor opens github.com/AutoByteus/autobyteus-skills | Sees README.md of `main` and the About box | No product link; deprecated skill first; empty About | README, repo API | High |

## Structural And Payload Surface Inventory

- Content surfaces: `AutoByteus/.github:profile/README.md`; `autobyteus-workspace:README.md` (+ possibly a new docs file for moved developer content); `autobyteus-skills:README.md`; About fields of 2 repos; org description/website; screenshot image files.
- No runtime code, APIs or persisted data are affected.

## Supplement Inventory

| Path | Purpose | Owner | Related IDs | Status | Approval applicability |
| --- | --- | --- | --- | --- | --- |
| None yet | | | | | |

## Unknowns

- U-1: which core wording the founder picks (DEC-001).
- U-2: public link target for "desktop download" and "Android APK" once v1.5.15 is published (expected: autobyteus.com and the GitHub release page).

## Additional evidence (2026-12-07, after DEC-001)

| Date | Type | Source | Finding |
| --- | --- | --- | --- |
| 2026-12-07 | Command | `gh api repos/AutoByteus/autobyteus-workspace/releases/latest` | v1.5.15 published 19:45Z; first only the APK, 8 assets a few minutes later (upload in progress) |
| 2026-12-07 | Doc | `GLOSSARY.md`, `agent_communication.md`, `remote_access.md`, release notes at 9ab48cc582 | Runtimes (Codex App Server, Claude Agent SDK, Antigravity CLI, Grok Build, DeepSeek Harness); peer-node messages and delegation with files; phone run list, New run, Settings, stop; private network pairing |
| 2026-12-07 | Command | `git grep "README.md#"` at 9ab48cc582 | Only TESTING.md 783-784 link root README anchors (packaged E2E, local full-stack) |
| 2026-12-07 | Command | `git grep autobyteus.mp4` in `.github` at a4ce047 | Nothing references the 15.6 MB video |
| 2026-12-07 | Command | skills repo `git grep skill-infographics`; `gh search code` | No link to the heading anchor |

## Supplement Inventory (current)

| Path | Purpose | Owner | Related IDs | Status | Approval applicability |
| --- | --- | --- | --- | --- | --- |
| `page-texts.md` | Normative page texts and fields | Solution Designer | REQ-001..008 | v1 | Founder's approval required (DEC-002) |
| `follow-ups.md` | Follow-ups | All roles | FU-001, FU-002 | open | — |
