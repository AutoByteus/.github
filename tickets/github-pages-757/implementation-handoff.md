# Implementation Handoff — github-pages-757

## Upstream Artifact Package

- Upstream review applicability and handoff-rule result: Small / Low, direct implementation; the founder waived review and the separate API/E2E round (DEC-009). Text first, pictures second.
- Requirements doc: [`requirements-doc.md`](requirements-doc.md) (Approved, SR-007)
- Investigation notes: [`investigation-notes.md`](investigation-notes.md)
- Solution revision record: [`solution-revision-record.md`](solution-revision-record.md)
- Design spec: [`design-spec.md`](design-spec.md)
- Supplemental task artifacts: [`page-texts.md`](page-texts.md) v4 (approved 2026-12-09), [`handoff-to-implementation.md`](handoff-to-implementation.md)
- Design review report: `N/A — not applicable` (DEC-009)
- Architecture review revision record: `N/A — not applicable`
- Triggering rework report: N/A

## Current Implementation Summary

All three pages are published with the approved text, their pictures and the About fields. The organization page links the founder's new demo video.

- Implementation cycle: `Initial` (two rounds of one handoff)
- Implementation revision record: [`implementation-revision-record.md`](implementation-revision-record.md)
- Current implementation revision ID: `IR-002`
- Related solution revision IDs: SR-007
- Related architecture-review, code-review, API/E2E, delivery revision IDs: N/A
- Triggering finding IDs: N/A

| Repository | Ticket branch | Published |
| --- | --- | --- |
| `AutoByteus/.github` | `codex/autobyteus-757-core-wording` | `main` at `354de06` (merge `61f9677` for the text, then `a66f923` video, `354de06` picture) |
| `AutoByteus/autobyteus-workspace` | `codex/autobyteus-757-readme` (`22a21517ea`, `bbe798da31`) | `personal` at `4c02f94631` (merges `ff129736c8`, `4c02f94631`, each `--no-ff` from `finalize/autobyteus-757-readme`, Secret Gate passed before each push) |
| `AutoByteus/autobyteus-skills` | `codex/autobyteus-757-readme` (`8be568e`), `codex/autobyteus-757-picture` (`3da6b3e`) | `main` at `fa831c6` (PR #13 merged as `d3f65d5`, PR #14 as `fa831c6`) |

About fields set with `gh api -X PATCH orgs/AutoByteus` and `gh repo edit` (AC-004).

## The founder's change after v4

In this conversation on 2026-12-09 the founder asked: "can you use this video in the github page https://www.youtube.com/watch?v=hzZEj8Mg29s this is our demo video". The organization page's "Watch the demo" now links `hzZEj8Mg29s` with its `maxresdefault.jpg` thumbnail (the old `hqdefault` of the new video has letterbox bars). `page-texts.md` still names the old video `_z7Scq7XDmc`: the Solution Designer records the change there. The build script applies the change, so the text check compares against v4 plus this one change.

## Routing Classification

- Task size: `Small`; Architecture risk: `Low` (design-spec "Task Size And Architectural Risk").
- Classification confirmed: `Confirmed`. Markdown, PNG files and GitHub metadata only; every README heading kept.
- Selected route: Solution Designer (no API/E2E round under DEC-009; no rule matches, so the result returns to the sender).
- Lightweight implementation self-review completed: `Yes` (below).
- New design impact or escalation trigger: `None`. The pictures needed no real data.

## Reviewed Behavior Implementation Trace

| Behavior ID | Approved Change / Preserved Outcome | Implemented Path / Key Files | Result |
| --- | --- | --- | --- |
| BEH-001 | Organization page first screen, logo, picture, links, fields; the demo video kept (now the new one) | `.github:profile/README.md`, `profile/images/autobyteus-icon.svg`, `profile/images/agent-team-run.png`; org description and website | Live, checked signed out |
| BEH-002 | Main README new top, then every developer section unchanged | `autobyteus-workspace:README.md` lines 1-41, `docs/images/readme/agent-team-run.png`; repo fields | Live; developer content byte-identical; 17 headings kept |
| BEH-003 | Skills README top, `## Skills`, deprecated entry last under `## Deprecated` | `autobyteus-skills:README.md`, `docs/images/autobyteus-skills-page.png`; repo fields | Live; all 12 entries unchanged |

- Changes stayed within the Scope Guardrail: `Yes`. Wording copied by script from `page-texts.md`, never typed by hand.

## Key Files Or Areas

- The three READMEs; `.github/DESIGN.md` (new, short, as the design spec describes); `.github/profile/autobyteus.mp4` removed (referenced by nothing).
- Scripts in [`evidence/scripts/`](evidence/scripts/): `build_pages.py` writes the pages from `page-texts.md` (`--pictures` adds the picture lines); `verify_pages.py` checks them.

## Pictures (AC-003, QR-001, QR-002)

| File | Size | Pixels | Content |
| --- | --- | --- | --- |
| `agent-team-run.png` (`.github` and workspace) | 480,225 bytes | 2880 × 1920 | Made-up "Notes App Team" (Product Lead, Frontend Engineer, QA Tester) on the made-up Task "Add a dark mode toggle to our notes app. Put it in the header and remember the choice between visits."; the lead's plan and its `send_message_to` handoffs; the Team panel with the handoff message to the Frontend Engineer |
| `autobyteus-skills-page.png` | 345,716 bytes | 2880 × 1920 | The Skills page listing the public autobyteus-skills repository, loaded with `importGitHubSkillSource` |

How they were made:

- App: the public **v1.5.15** macOS arm64 build (`gh release download v1.5.15`), copied from the dmg to a scratch folder; signature verified; it has `isolated-launch.json`. Not the founder's installed app (1.5.16-beta.1).
- Launch: `env -i PATH=… HOME=<scratch>/home TMPDIR=<scratch>/tmp LANG=en_US.UTF-8 AUTOBYTEUS_TEST_VAULT=<home>/.autobyteus-test/vault node autobyteus-web/scripts/isolated-app/cli.mjs start --app <scratch app> --data-root <scratch>/data`, scratch folder under `/tmp` so no path shows a user name. The e2e profile uses the mock keychain. The test vault was read read-only for the model calls (claude-fable-5 on the AutoByteus runtime).
- Content: three agents and the team created through the renderer's GraphQL; the Task typed into the team's run box; the run went on for real (plan, handoff to the Frontend Engineer, implementation, handoff to QA).
- Framing: the page viewport was set to 1440 × 960 at scale 2 (`Emulation.setDeviceMetricsOverride`). The selected message hides a later message whose detail showed a scratch path; the automation's focus outline was removed before the Skills screenshot.
- Cleanup: instance stopped (`stop iso-50632-fade`: both ports released); the scratch folder and the app copy deleted by exact name; no process left.
- Inspected every picture by eye: no founder names, agents, runs or paths.

## Important Assumptions

- The founder's video message replaces the video in `page-texts.md` §1; the other two pages never had a video.

## Known Risks

- None known. GitHub's `releases/latest` must keep pointing at a stable release with the APK and desktop files (it is v1.5.15 today).

## Task Design Health Assessment Implementation Check

- Change posture: `Behavior Change` (content). Root cause: `No Design Issue Found`. Refactor: `No Refactor Needed`.
- Implementation matched the assessment: `Yes`. Routed as Design Impact: `N/A`.

## Legacy / Compatibility Removal Check

- Backward-compatibility mechanisms: `None`. Legacy retained: `No`.
- Dead code in touched areas removed: `Yes` (the unused `profile/autobyteus.mp4`).
- Dead code found elsewhere: `None`. Shared structures: `N/A`. Size guardrails: `N/A` (no source files).

## Persisted Data Transition Check

- `Not Affected`.

## Environment Or Dependency Notes

- Both target repositories moved after the design (workspace `personal` reached v1.5.16-beta.1 + 1, skills `main` merged PR #12). Neither change touched the replaced regions; the text applies to the current heads, and `verify_pages.py` compares with them.
- The isolated instance ran at a 1-minute load of about 21-26 (TESTING.md threshold 20); it was the only heavy item I ran, and no test suite ran.

## Checks Run

| Check ID | Command Or Steps | Commit Tested | Environment | What It Checks | Criteria | Result | Evidence Files | Look For |
| --- | --- | --- | --- | --- | --- | --- | --- | --- |
| IMP-01 | `python3 -I verify_pages.py page-texts.md <3 pages> <old READMEs>` | `.github` `1084016`, workspace `22a21517ea`, skills `8be568e` | macOS, Python 3.9 | Text equals §1-§3 (no pictures); developer content byte-identical; headings; skill entries and order | AC-001, AC-005 | Pass | `evidence/ir-001-text-check.txt` | `RESULT PASS` |
| IMP-02 | `link_check.sh` (curl -sL, no credentials) | same | macOS, curl | Every link of the three first screens; `releases/latest` has the APK and dmg/exe/AppImage | AC-002 | Pass | `evidence/ir-001-link-check.txt` | 13 × `200`; `releases/latest: v1.5.15 apk: [...]` |
| IMP-03 | `live_check.sh` (unauthenticated API and pages) | live after round 1 | macOS, curl | About fields; headline rendered; Docker anchor id on the workspace page | AC-002, AC-004 | Pass | `evidence/ir-001-live-check.txt` | `docker anchor ids 1` |
| IMP-04 | `verify_pages.py … --pictures` | `.github` `354de06`, workspace `bbe798da31`, skills `3da6b3e` | macOS | As IMP-01, with the picture lines and the new video | AC-001, AC-005 | Pass | `evidence/ir-002-text-check.txt` | `RESULT PASS` |
| IMP-05 | `link_check.sh` | same | macOS, curl | As IMP-02, with the new video and thumbnail | AC-002 | Pass | `evidence/ir-002-link-check.txt` | 13 × `200` |
| IMP-06 | `live_check.sh` | live after round 2 | macOS, curl | As IMP-03, plus picture references, new video and raw picture files | AC-002, AC-003, AC-004 | Pass | `evidence/ir-002-live-check.txt` | `picture refs`, `200 480225 bytes`, `200 345716 bytes` |

- Base merged this round: the ticket branches were made from the moved heads (above); no later merge.
- Not run, and why: a visual check of the rendered pages in a signed-out browser (`curl` shows the rendered HTML has the headline, picture references and anchors; a person looking at the pages is the remaining check).

## Lightweight Self-Review

- Wording: copied by script from the approved blocks; the only difference from v4 is the founder's video.
- Pictures: inspected by eye; made-up content only; size and width limits met.
- Links and anchors: all open signed out; README anchors kept.
- Nothing outside scope changed; autobyteus.com, autobyteus-agents and the workspace's rule files untouched.

## Frontend Rendered-Result Check

- `Not Applicable` for product UI (GitHub renders the Markdown). The pictures were inspected as described above.

## Left For Delivery

- Clean up: `.github` worktree `autobyteus-757-core-wording` and branch `codex/autobyteus-757-core-wording` (remote too); workspace worktree `autobyteus-worktrees/autobyteus-757-readme` with branches `codex/autobyteus-757-readme` (remote too) and `finalize/autobyteus-757-readme`; skills worktree `autobyteus-skills-worktrees/autobyteus-757-readme` with branches `codex/autobyteus-757-readme`, `codex/autobyteus-757-picture` (remote too). The ticket documents of this round are on the `.github` ticket branch, not yet on `main`.
