# Handoff — github-pages-757 → Implementation Engineer

- Result: `Architecture Design Complete`, `task_size=Small`, `architectural_risk=Low` → direct implementation.
- Package: `github-pages-757`, SR-007 (2026-12-09). Task autobyteus-757, Project `project_a1377344-25db-482a-97cc-ecfdb0fb495a`; requested by `/project_task_manager` for the founder.
- Ticket folder: `/Users/normy/autobyteus_org/autobyteus-org-github-page-worktrees/autobyteus-757-core-wording/tickets/github-pages-757/` (repository `AutoByteus/.github`, branch `codex/autobyteus-757-core-wording`, base `origin/main` a4ce047, ticket docs committed locally, not pushed).

## What to do

Make the three GitHub pages say **exactly** [`page-texts.md`](page-texts.md) v4, which the founder approved on 2026-12-09 ("yesss. its just content change, publish immediately"). Not one word changes; a wording problem comes back to me as a `Requirement Gap`.

**The founder's decision DEC-009 (2026-12-09): "i think no need to review at all, just pure texts".** So:
- No architecture review, no code review, no separate API/E2E round for this ticket.
- **Text first, published at once.** Do not let the text wait for screenshots: the first publish leaves out the `[picture: …]` lines. The pictures follow in a second commit in this ticket.
- The checks that remain belong to publishing: the published text equals `page-texts.md` v4 (AC-001); every link opens for a signed-out visitor, and the Docker anchor lands (AC-002); About fields set (AC-004); README headings kept (AC-005).

### Round 1: text (now)

1. `AutoByteus/.github` — in this worktree: `profile/README.md` from §1 (without the picture line); `profile/images/autobyteus-icon.svg` (copy of `autobyteus-workspace-superrepo/autobyteus-web/public/autobyteus-icon.svg`); remove `profile/autobyteus.mp4` (nothing references it; design spec Removal plan); add a short root `DESIGN.md` as the design spec describes.
2. `AutoByteus/autobyteus-workspace` — new worktree from `origin/personal` (head 9ab48cc582 = tag v1.5.15, so the tag rule holds), branch `codex/autobyteus-757-readme`: replace README lines 1-3 with §2 (without the picture line); everything from `## Workspace projects` on stays unchanged.
3. `AutoByteus/autobyteus-skills` — new worktree from `origin/main` (44c8f5e), branch `codex/autobyteus-757-readme`: §3 (without the picture line), heading rename, deprecated entry moved. Leave the untracked `bilingual-author-style-writer/optimization-analysis.md` in the main clone alone (not ours).
4. About fields as `page-texts.md` lists them (`gh api` / `gh repo edit`), applied when the text is published.

### Round 2: pictures (right after)

`agent-team-run.png` (org page, main README) and `autobyteus-skills-page.png` (skills README) from an isolated instance (`pnpm isolated-app start`; `docs/isolated-app-instances.md`), started under `env -i` with an allowlist and a scratch data root, with made-up content only (for example a made-up Task "Add a dark mode toggle to a notes app" for a team). Nothing of the founder's: no real runs, agents, paths or names. Real model calls, if needed, only with the test vault (AGENTS.md: `AUTOBYTEUS_TEST_VAULT=~/.autobyteus-test/vault`). PNG ≤ 600 KB, ≥ 1400 px wide. Then add the picture lines from `page-texts.md` and publish again.

## Files

- [`requirements-doc.md`](requirements-doc.md) (Approved, SR-007), [`design-spec.md`](design-spec.md), [`page-texts.md`](page-texts.md) (approved v4, normative), [`investigation-notes.md`](investigation-notes.md), [`solution-revision-record.md`](solution-revision-record.md), [`follow-ups.md`](follow-ups.md) (FU-001, FU-002, not for this ticket).

## Not changed

autobyteus.com; the positioning file; autobyteus-agents; DESIGN.md, TESTING.md, RELEASE.md of autobyteus-workspace.

## Done when (Task)

The three pages are published and checked as a signed-out visitor sees them (links work), the About fields are set, and the worktrees and branches are finalized and cleaned up. Delivery returns `Delivery Completed` to the Solution Designer.

## Route recorded

2026-12-09: `get_handoff_rules` → Small/Low rule → sent to `/implementation_engineer` (run `implementation_engineer_fac3fd5dc48445a8b1be8035ba6d1517`), delivered.
