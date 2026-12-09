# Page texts — github-pages-757

Normative text for the three GitHub pages and their About fields. Implementation copies it word for word; only the
image file names and the bracketed `[picture: …]` placeholders become real images. A change to any wording goes back
to the Solution Designer and the founder.

Status: draft v4 (2026-12-08; v2 + the founder's public teams in item 1; Job Application Team left out, DEC-008), the founder's structure (headline, then "Supports" with four items); APPROVED by the founder 2026-12-09: "yesss. its just content change, publish immediately" (DEC-002). Later the same day the founder changed the demo video (DEC-010): "can you use this video in the github page https://www.youtube.com/watch?v=hzZEj8Mg29s this is our demo video". v1 (2026-12-07) is in git history (6bc3107).

Shared links (used on all three pages):

| Label | URL |
| --- | --- |
| autobyteus.com | https://autobyteus.com |
| Desktop download | https://autobyteus.com |
| iPhone and iPad | https://apps.apple.com/app/id6777895941 |
| Android APK | https://github.com/AutoByteus/autobyteus-workspace/releases/latest |
| Docker | https://github.com/AutoByteus/autobyteus-workspace#run-the-published-server-docker |

---

## 1. Organization page — `AutoByteus/.github:profile/README.md` (replaces the whole file)

```markdown
<p align="center">
  <img src="images/autobyteus-icon.svg" width="72" alt="AutoByteus logo">
</p>

<h1 align="center">AutoByteus</h1>

<p align="center"><strong>Human-Guided, Self-Improving Agent Team Orchestration Platform</strong></p>

Run teams of specialist agents for end-to-end work, on your own computers. You guide the work; your feedback becomes better skills.

**[autobyteus.com](https://autobyteus.com)** · [Desktop download](https://autobyteus.com) · [iPhone and iPad](https://apps.apple.com/app/id6777895941) · [Android APK](https://github.com/AutoByteus/autobyteus-workspace/releases/latest) · [Docker](https://github.com/AutoByteus/autobyteus-workspace#run-the-published-server-docker)

[picture: images/agent-team-run.png — "An agent team working on a Task in the AutoByteus desktop app"]

## Supports

1. **Ready-made agent teams, with mixed runtimes on your own subscriptions.** Use the teams we use every day, or build your own:
   - **[Software Engineering Team](https://github.com/AutoByteus/autobyteus-agents/tree/main/agent-teams/software-engineering-team)**, a software factory: from requirements and design through build, tests, review and release. It builds AutoByteus itself.
   - **[Marketing Team](https://github.com/AutoByteus/autobyteus-agents/tree/main/agent-teams/marketing-team)**: creates content with you, publishes what you approve on your social media channels and measures how it did.
   - More in [autobyteus-agents](https://github.com/AutoByteus/autobyteus-agents): video, research, articles and others.

   Each member of a team can run on its own agent runtime. Six are supported: AutoByteus, Codex App Server, Claude Agent SDK, Antigravity CLI, Grok Build and DeepSeek Harness. Use the subscriptions you already have (ChatGPT for Codex, Claude, Grok, Antigravity), API keys, or local models through Ollama and LM Studio. Teams connect into organizations with handoff rules, and a Project Task Manager hands Tasks to whole teams.
2. **Your computers as one private network of nodes.** Your desktop app, Docker nodes and other computers are nodes. Connect them over Tailscale, your VPN or your local network: they find each other and pair in one click. Agents on different nodes message each other and delegate Tasks to each other, files included.
3. **iPhone and Android, securely.** Pair your phone by scanning a short-lived QR code. It gets its own phone credential and reaches your nodes over your private network. Follow your runs, start new ones and direct the work from anywhere.
4. **Vertical AI applications.** Build an application with its own interface and backend, with agents or agent teams doing the work, using the AutoByteus application SDK. Run it inside AutoByteus, beside it or full screen. Share it as one file, or publish it in AutoByteus's signed applications list. Two open-source applications are there today:
   - **[Proofline](https://github.com/AutoByteus/autobyteus-proofline):** drug-target dossiers in a minute; every claim carries a quote, checked against its source.
   - **[Lead Radar](https://github.com/AutoByteus/autobyteus-lead-radar):** finds public posts from people who need your product, scores them as leads and drafts replies for you to approve.

Local-first and open source.

## Watch the demo

[![Watch the AutoByteus demo on YouTube](https://img.youtube.com/vi/hzZEj8Mg29s/maxresdefault.jpg)](https://www.youtube.com/watch?v=hzZEj8Mg29s)

## Repositories

- **[autobyteus-workspace](https://github.com/AutoByteus/autobyteus-workspace)**: the source of AutoByteus: desktop app, server, phone apps and the application SDK.
- **[autobyteus-agents](https://github.com/AutoByteus/autobyteus-agents)**: ready-made agents and agent teams, including the Software Engineering Team.
- **[autobyteus-skills](https://github.com/AutoByteus/autobyteus-skills)**: skills the agents use.
- **[autobyteus-applications](https://github.com/AutoByteus/autobyteus-applications)**: the signed applications list and how to publish an application in it.
```

Organization fields: description `Human-guided, self-improving agent team orchestration platform. Local-first and open source.`; website `https://autobyteus.com`.

---

## 2. Main repository — `AutoByteus/autobyteus-workspace:README.md`

New top (replaces lines 1–3: the title and "Monorepo workspace for the AutoByteus TypeScript platform."):

```markdown
<p align="center">
  <img src="autobyteus-web/public/autobyteus-icon.svg" width="72" alt="AutoByteus logo">
</p>

<h1 align="center">AutoByteus</h1>

<p align="center"><strong>Human-Guided, Self-Improving Agent Team Orchestration Platform</strong></p>

Run teams of specialist agents for end-to-end work, on your own computers. You guide the work; your feedback becomes better skills.

**[autobyteus.com](https://autobyteus.com)** · [Desktop download](https://autobyteus.com) · [iPhone and iPad](https://apps.apple.com/app/id6777895941) · [Android APK](https://github.com/AutoByteus/autobyteus-workspace/releases/latest) · [Docker](#run-the-published-server-docker)

[picture: docs/images/readme/agent-team-run.png — same picture as the organization page]

## Supports

(the same four items as the organization page, word for word, followed by "Local-first and open source.")

## Get AutoByteus

- **Desktop app** for macOS, Windows and Linux: [autobyteus.com](https://autobyteus.com), or the files of the [latest release](https://github.com/AutoByteus/autobyteus-workspace/releases/latest).
- **iPhone and iPad:** [AutoByteus in the App Store](https://apps.apple.com/app/id6777895941). It connects to your own AutoByteus desktop app or node; with no node yet, **Try demo** on its start screen gives a first look.
- **Android:** the APK in the [latest release](https://github.com/AutoByteus/autobyteus-workspace/releases/latest).
- **Docker node:** see [Run The Published Server Docker](#run-the-published-server-docker) below.

## For developers

This repository is the AutoByteus monorepo: the desktop app, the server, the phone apps and the application SDK, all in TypeScript except the native phone wrappers. To build your own application, start with [Custom application development](#custom-application-development).
```

Everything from today's `## Workspace projects` to `## License` follows unchanged, with the same headings (so every
existing link to a README anchor, for example TESTING.md's `#packaged-electron-apie2e-testing` and
`#local-full-stack-development`, keeps working).

Repository fields: description `AutoByteus: human-guided, self-improving agent team orchestration platform. Mixed-runtime agent teams, a private network of your own nodes, iPhone and Android apps, and vertical AI applications.`; website `https://autobyteus.com`; topics `ai-agents`, `agent-teams`, `multi-agent`, `agent-orchestration`, `ai-applications`, `local-first`, `self-hosted`, `desktop-app`, `tailscale`, `typescript`.

---

## 3. Skills repository — `AutoByteus/autobyteus-skills:README.md`

New top (replaces lines 1–3: the title and "This repository contains reusable Codex skills used across AutoByteus projects."):

```markdown
# AutoByteus Skills

Reusable skills for AutoByteus agents and agent teams. Each skill is a folder with a `SKILL.md`, so Codex and other agents that read skills can use it too.

**[AutoByteus](https://autobyteus.com)** is a human-guided, self-improving agent team orchestration platform: agent teams with mixed runtimes on your own subscriptions, a private network of your own nodes, iPhone and Android apps, and vertical AI applications. Its agents use these skills. **[autobyteus.com](https://autobyteus.com)** · [Desktop download](https://autobyteus.com) · [iPhone and iPad](https://apps.apple.com/app/id6777895941) · [Android APK](https://github.com/AutoByteus/autobyteus-workspace/releases/latest) · [Docker](https://github.com/AutoByteus/autobyteus-workspace#run-the-published-server-docker)

[picture: docs/images/autobyteus-skills-page.png — "Skills in the AutoByteus desktop app"]
```

Then the list, with its heading renamed from `## Skill Infographics` to `## Skills` (most entries have no
infographic): every current skill entry unchanged, in today's order, except **Software Engineering Workflow Skill**,
which moves, unchanged (its deprecation note and image included), under a new `## Deprecated` heading placed after the
last skill (Video Audio Editing) and before `## Engineering Guides`, which stays as it is.

Repository fields: description `Reusable skills for AutoByteus agents and agent teams (SKILL.md folders).`; website `https://autobyteus.com`; topics `agent-skills`, `ai-agents`, `skills`, `codex`, `autobyteus`.

---

## Pictures (all from an isolated instance with made-up data; nothing of the founder's)

| File | Shows | Used on |
| --- | --- | --- |
| `agent-team-run.png` | The desktop app with an agent team run open: the team's members on the left, a conversation in which the coordinator hands a made-up Task to a member | Organization page, main README |
| `autobyteus-skills-page.png` | The desktop app's Skills page listing skills | Skills README |
| `autobyteus-icon.svg` | The official logo (`autobyteus-web/public/autobyteus-icon.svg`) | Organization page (copy); main README (existing file) |
