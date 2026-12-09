# Requirements Document

## Document Status

- Status: `Approved`
- Current solution revision ID: `SR-008`
- Package identifier: `github-pages-757`
- Request / ticket: autobyteus-757 (Project `project_a1377344-25db-482a-97cc-ecfdb0fb495a`)
- Requested by: `/project_task_manager` (run `project_task_manager_7c8dce0c4a8b44f88e776a83809dee03`), for the founder
- Requirements owner: Solution Designer
- Date: 2026-12-07
- Approved by and reference: `Solution Designer within the direction (user informed)`; the core (DEC-001) by the founder, who left the pick to the Solution Designer: "Which one you think best then choose that one" (2026-12-07); A2 chosen and the founder told in the same conversation.
- Exact approved requirements baseline / solution revision: this document at SR-003
- Behavior-defining supplements and their approved versions: [`page-texts.md`](page-texts.md) v4, approved by the founder 2026-12-09 (DEC-002).

## Problem And Desired Outcome

- Problem: the three public GitHub pages a visitor meets first do not say the core of AutoByteus, and none says where to get the app. The founder: "now it does not hit the core anymore" (2026-12-07). The core, in his words (2026-12-07): agent teams (not only the software engineering team), agent communication across nodes, private network support for agent nodes, and phone control.
- Affected actors: visitors of github.com/AutoByteus, of the main repository and of the skills repository (developers, potential users, investors).
- Desired outcome: each page's first screen says what AutoByteus is, what you get, shows a picture and how to get it, in the founder's approved wording; developer content stays available.
- Observable definition of success: a signed-out visitor sees the approved text, a picture and working links on the three pages, and the About fields are filled.

## Relevant Current And Desired Behavior

| Behavior ID | Kind | Related Scenario IDs | Evidence-Backed Current Behavior | Desired Behavior | Intentionally Preserved Behavior | Investigation Evidence |
| --- | --- | --- | --- | --- | --- | --- |
| BEH-001 | User | SCN-001 | Org page: "workspace for AI agents, teams, and organizations"; no website/download; org description and website empty | Approved core, logo, picture, get-it links, Supports list; org description and website set; the founder's new demo video (DEC-010) | A demo video section; links to the workspace, agents and skills repositories | investigation-notes Source Log |
| BEH-002 | User | SCN-002 | Main README starts "Monorepo workspace …"; About empty | The same core first screen and a Get AutoByteus section, then "For developers" | Every developer section from `## Workspace projects` to `## License`, unchanged, with the same headings, so existing anchor links work | README.md at 9ab48cc582; TESTING.md lines 783-784 link README anchors |
| BEH-003 | User | SCN-003 | Skills README: no product link; deprecated skill first; About empty | Says what the skills are, introduces AutoByteus with links and a picture; deprecated skill last | Every skill entry, its text and image | skills README at 44c8f5e |

## Stakeholders, Actors, And Outcomes

| Actor / Stakeholder | Goal Or Responsibility | Required Outcome | Important Constraint |
| --- | --- | --- | --- |
| Visitor (signed out) | Understand AutoByteus and get it | First screen answers what, what you get, how to get it | Only true 1.5.15 claims |
| Developer | Build or contribute | Finds all developer content | Nothing lost; anchors work |
| Founder | Owns the wording | Approves the final text before anything is public | Nothing public before his yes |

## Scope Guardrail (Mandatory)

### In-Scope Use Cases

| Use-Case ID | Use Case | Related Scenario IDs |
| --- | --- | --- |
| UC-001 | A visitor of github.com/AutoByteus learns what AutoByteus is and gets it | SCN-001 |
| UC-002 | A visitor of the main repository learns the same and finds developer content | SCN-002 |
| UC-003 | A visitor of the skills repository finds the product behind the skills | SCN-003 |

### Out Of Scope

- The website autobyteus.com; the marketing positioning file; READMEs of other repositories (autobyteus-agents and the rest); the app itself; the v1.5.15 release (autobyteus-756); skills missing from the skills README list.

### Non-Goals

- No customer, number, star or benchmark claims; nothing that stable 1.5.15 does not do.

### Preserved Behavior Boundary

- BEH-002 developer content and its anchors; BEH-003 skill entries; the demo video link (BEH-001).
- Project rule files (DESIGN.md, TESTING.md, RELEASE.md) of autobyteus-workspace are not changed.

### Prerequisites

| Prerequisite ID | Finding And Evidence | Blocks (REQ / AC IDs) | Sent To (agent) / Task Key | Status |
| --- | --- | --- | --- | --- |
| PRE-001 | Publishing waits for the v1.5.15 release | REQ-007 | autobyteus-756 | delivered: GitHub release v1.5.15 published 2026-12-07T19:45Z (`gh api …/releases/latest` → v1.5.15) |

### Review Authority

- Standard: blocking findings cite a REQ/AC/BEH ID; new behavior is a `Requirement Gap`; wording changes go to the founder.

## Requirements

| Requirement ID | Requirement | Related Behavior IDs | Priority | Rationale | Feasibility Evidence | Source / Decision Reference |
| --- | --- | --- | --- | --- | --- | --- |
| REQ-001 | Each page's first screen uses the approved core: the A2 headline, one short line, then a "Supports" list with the founder's four items (2026-12-08): agent teams with mixed runtimes on your own subscriptions; your computers as a private network of nodes whose agents message and delegate Tasks to each other; iPhone and Android, securely; vertical AI applications (build, run, share as a file, publish in the signed list; Proofline and Lead Radar) | BEH-001..003 | Must | The founder's words | N/A | DEC-001 |
| REQ-002 | Each first screen links autobyteus.com and shows how to get it: desktop download, App Store id6777895941, Android APK, Docker | BEH-001..003 | Must | Task "Scope"; positioning: always link autobyteus.com | N/A | Task |
| REQ-003 | Each first screen has a picture from an isolated instance with made-up data; nothing of the founder's | BEH-001..003 | Must | Task "Rules" | N/A | Task |
| REQ-004 | Org description and website, and each repository's description, website and topics, are set | BEH-001..003 | Must | Task "Scope" | N/A | Task |
| REQ-005 | All developer content of the main README stays, below the first screen, with its headings unchanged | BEH-002 | Must | Task "Scope" | N/A | Task |
| REQ-006 | Every claim is true of stable 1.5.15; no customer, number or benchmark claims | all | Must | Task "Rules" | N/A | Task |
| REQ-007 | Nothing public changes before the founder approves the final text; publishing only after the v1.5.15 release | all | Must | Task "Rules" | N/A | Task, DEC-002 |
| REQ-008 | The product name is written AutoByteus, and the official logo is used next to it | BEH-001, BEH-002 | Should | Global memory (founder 2026-11-24, 2026-11-26) | N/A | semantic-global |

## Acceptance Criteria

| AC ID | Related REQ IDs | Related Behavior / Scenario IDs | Preconditions / Trigger | Observable Expected Outcome | Alternate / Failure | Verification Intent |
| --- | --- | --- | --- | --- | --- | --- |
| AC-001 | REQ-001, REQ-006, REQ-008 | BEH-001..003 | Published pages | The text on each page equals `page-texts.md` as the founder approved it, word for word | Any difference fails | Diff the rendered/committed text against `page-texts.md` |
| AC-002 | REQ-002 | BEH-001..003 | Signed out (private browser or `curl` without credentials) | Every link on the three first screens opens (HTTP 200 after redirects, or the App Store page); the Docker anchor lands on its section; the Android link shows a release with an `.apk` | A 404 or missing anchor fails | Signed-out link check with evidence |
| AC-003 | REQ-003 | BEH-001..003 | Pictures committed | Each first screen shows its picture; the picture comes from an isolated instance, with made-up names and content only | Founder's data, real run names or paths fail | Inspect the pictures; implementation records how each was made |
| AC-004 | REQ-004 | BEH-001..003 | After publishing | `gh api` shows the org description/website and both repositories' description, homepage and topics as `page-texts.md` says | Missing field fails | `gh api` output as evidence |
| AC-005 | REQ-005 | BEH-002 | New README | Every `##` heading of today's README from `Workspace projects` to `License` is present with the same text and content; TESTING.md's README links resolve | A lost section or anchor fails | Heading/content diff against 9ab48cc582 |
| AC-006 | REQ-007 | all | Before publishing | The founder's approval of the final text is recorded with his words; nothing was merged or changed on GitHub before it | Publishing before it fails | Approval record; git/`gh` timestamps |

## Relevant Scenarios And Journeys

| Scenario ID | Kind | Actor | Goal | Entry Surface | Starting Condition | Steps | Expected Outcome | Alternate / Error | Validity | Evidence | REQ / AC |
| --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- | --- |
| SCN-001 | User | Visitor | Learn what AutoByteus is and get it | github.com/AutoByteus | Signed out | Opens the org page, reads the first screen, follows a get-it link | Understands the core; reaches a download, the App Store, the APK or the Docker guide | — | Supported Normal Scenario | Task; GitHub profile README behavior | REQ-001..004, AC-001..004 |
| SCN-002 | User | Visitor or developer | Same, or build from source | github.com/AutoByteus/autobyteus-workspace | Signed out | Reads the first screen; scrolls to For developers | Gets the app, or finds setup and docs | — | Supported Normal Scenario | README | REQ-001..005, AC-001..005 |
| SCN-003 | User | Skills visitor | Find the product behind the skills | github.com/AutoByteus/autobyteus-skills | Signed out | Reads the top; follows autobyteus.com | Knows the skills serve AutoByteus agents; reaches the product | — | Supported Normal Scenario | skills README | REQ-001..004, AC-001..004 |

## UI, Interaction, And Experience Requirements

- Applicable: `No` (GitHub renders the Markdown; no product UI changes). Product design fields: `N/A — not applicable`.

## Quality And Non-Functional Requirements

| Quality ID | Related IDs | Area | Requirement | Conditions | Verification |
| --- | --- | --- | --- | --- | --- |
| QR-001 | REQ-003 | Privacy | No founder data in any picture | All pictures | AC-003 |
| QR-002 | REQ-003 | Other | Each picture file at most 600 KB, at least 1400 px wide | All pictures | File size and dimensions |

## Data Continuity And Acceptable Loss

- Persisted or external data affected: `No` (Markdown and GitHub metadata only; the old text stays in git history).

## External Contracts And Dependencies

| Contract / Dependency | Required Behavior Or Constraint | Evidence / Authority | Uncertainty Or Risk |
| --- | --- | --- | --- |
| GitHub org profile | `profile/README.md` of the public `.github` repository is shown on the org page; relative image paths resolve inside that repository | GitHub docs (profile README) | Low |
| GitHub `releases/latest` | Points at the newest non-prerelease release (now v1.5.15, which has the APK) | `gh api …/releases/latest` 2026-12-07 | A later prerelease does not move it |
| App Store | https://apps.apple.com/app/id6777895941 opens the app page | `curl` → 301 to the app page | Low |

## Supplemental Artifacts

| Artifact Path | Purpose | Related IDs | Status | Approval |
| --- | --- | --- | --- | --- |
| [`page-texts.md`](page-texts.md) | Normative text of the three pages and their fields | REQ-001..008, AC-001, AC-004 | Draft v1 | Founder's approval required (DEC-002) |

## Assumptions

| ID | Assumption | Why | Validation | Status |
| --- | --- | --- | --- | --- |
| ASM-001 | The founder's website headline (2026-10-22) is his newer wording and overrides the positioning file (2026-10-12) | Task: his newer wording overrides | Dates in git; his choice of A2 | Confirmed by DEC-001 |

## Decisions

| Decision ID | Question | Why It Matters | Options / Evidence | Reasoning And Recommendation | Decision Owner | Status |
| --- | --- | --- | --- | --- | --- | --- |
| DEC-001 | The core: headline and first lines | Product wording | Round 1 A/B/C (SE team only; rejected), round 2 A2/B2/C2 | A2: same headline as autobyteus.com; first lines carry all four parts he named | Founder, who left the pick to the Solution Designer ("Which one you think best then choose that one") | Decided: A2 |
| DEC-007 | Page structure | The founder, 2026-12-08: "human guided self-improving agent team orchestration platform, and then … supports with items": (1) team members with different runtimes, how many, your own subscription; (2) connect your nodes into a private network, agents communicate and delegate Tasks; (3) Android and iOS, securely; (4) vertical AI applications: develop, run, publish, send the file; the two open-source ones | — | Adopted as page-texts.md v2 | Founder | Decided |
| DEC-008 | The Job Application Team on the public pages | The founder (2026-12-08) named his most-used teams: Software Engineering Team ("software factory"), Marketing Team (publishing on social media), Job Application Team | SE and Marketing teams are public in autobyteus-agents; the Job Application Team is only in the private repository autobyteus-private-agents | A visitor cannot get a team that is not public, so the line would promise something unavailable. Recommend: publish the team in autobyteus-agents first (its own Task; his decision, it is his private package) and then show it linked; otherwise leave it out | Founder: "no job application team not public thanks. does not have to be mentioned in in the page" (2026-12-08) | Decided: left out |
| DEC-002 | Approval of the final text (`page-texts.md`) | Task rule: nothing public before his approval | `page-texts.md` v4 | Shown in full 2026-12-08 | Founder: "yesss. its just content change, publish immediately" (2026-12-09) | Decided: approved v4 |
| DEC-009 | Review and timing | The founder: "i think no need to review at all, just pure texts" (2026-12-09) | — | No architecture review, no code review, no separate API/E2E round. Publish the approved text at once; pictures follow in a second commit the same ticket (the text must not wait for screenshots). Keep only the checks publishing itself needs: text equals page-texts.md v4, links open signed out | Founder | Decided |
| DEC-010 | The demo video on the organization page | The founder to the implementation engineer, 2026-12-09: "can you use this video in the github page https://www.youtube.com/watch?v=hzZEj8Mg29s this is our demo video" | Old `_z7Scq7XDmc` → new `hzZEj8Mg29s` | Adopted; published in `.github` a66f923 | Founder | Decided |
| DEC-003 | Where the main README's developer content goes | Task: "below or into docs" | Below, unchanged headings / into docs files | Below, unchanged: no content or anchor is lost, TESTING.md (a rule file) needs no link change; moving 580 lines into docs would only relocate them | Solution Designer | Decided |
| DEC-004 | Picture on each page | Task: "a picture" | App screenshot (isolated instance) / website tutorial thumbnails / demo video frame | Isolated-instance screenshots: the website's tutorial images may show the founder's real data; a team run shows the core; the skills page suits the skills repository | Solution Designer | Decided |
| DEC-005 | Skills README: list heading and deprecated entry | First screen of the skills page | Keep "Skill Infographics" / rename to "Skills"; move the deprecated skill last | Rename (most entries have no infographic; no link uses the anchor: `git grep`, `gh search code`); the deprecated skill goes last under "Deprecated", unchanged | Solution Designer | Decided |
| DEC-006 | The Docker link target | Each first screen | The README section / Docker Hub | The README's "Run The Published Server Docker" section: it has the launcher commands | Solution Designer | Decided |

### DEC-001 round 2 options (2026-12-07)

Round 1 (A/B/C, all built on the Software Engineering Team example) was rejected by the founder: "Why do you only mention software engineering agent team, you also didn't mention across node agent communication very important, and also private network support for agent nodes, also phone control right all important".

**A2 (chosen).** Headline *Human-Guided, Self-Improving Agent Team Orchestration Platform*; first lines: "Run teams of specialist agents for end-to-end work. Connect your computers into your own private network, where agents hand Tasks to agents on other machines, and direct it all from your phone."
**B2.** Headline *Agent teams across all your machines, directed from your phone.*
**C2.** Headline *Your agent organization: on your machines, on your network, in your pocket.*

## Traceability

| Requirement ID | Use-Case IDs | Behavior IDs | AC IDs | Scenario IDs | Supplemental Evidence |
| --- | --- | --- | --- | --- | --- |
| REQ-001 | UC-001..003 | BEH-001..003 | AC-001 | SCN-001..003 | page-texts.md |
| REQ-002 | UC-001..003 | BEH-001..003 | AC-002 | SCN-001..003 | page-texts.md links |
| REQ-003 | UC-001..003 | BEH-001..003 | AC-003 | SCN-001..003 | page-texts.md pictures |
| REQ-004 | UC-001..003 | BEH-001..003 | AC-004 | SCN-001..003 | page-texts.md fields |
| REQ-005 | UC-002 | BEH-002 | AC-005 | SCN-002 | — |
| REQ-006 | UC-001..003 | all | AC-001 | all | investigation-notes facts |
| REQ-007 | UC-001..003 | all | AC-006 | all | DEC-002 |
| REQ-008 | UC-001, UC-002 | BEH-001, BEH-002 | AC-001 | SCN-001, SCN-002 | — |

## Readiness Check

- Content ready for approval: `Yes`; approval recorded: `Yes` (within the direction, core by the founder's delegation); approved package ready for design: `Yes`.
