# Page texts — github-pages-757

Normative text for the three GitHub pages and their About fields. Implementation copies it word for word; only the
image file names and the bracketed `[picture: …]` placeholders become real images. A change to any wording goes back
to the Solution Designer and the founder.

Status: draft v1 (2026-12-07), core A2 chosen (DEC-001); waiting for the founder's approval of this text (DEC-002).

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

Run teams of specialist agents for end-to-end work. Connect your computers into your own private network, where agents hand Tasks to agents on other machines, and direct it all from your phone.

**[autobyteus.com](https://autobyteus.com)** · [Desktop download](https://autobyteus.com) · [iPhone and iPad](https://apps.apple.com/app/id6777895941) · [Android APK](https://github.com/AutoByteus/autobyteus-workspace/releases/latest) · [Docker](https://github.com/AutoByteus/autobyteus-workspace#run-the-published-server-docker)

[picture: images/agent-team-run.png — "An agent team working on a Task in the AutoByteus desktop app"]

## What you get

- **Agent teams and organizations.** Teams of specialist agents, organizations with handoff rules, and a Project Task Manager that hands Tasks to whole teams. Our Software Engineering Team builds AutoByteus itself.
- **Agents across nodes.** An agent on one computer messages agents on another and hands them Tasks, files included.
- **Your own private network of nodes.** Your desktop app, Docker nodes and other computers find each other and pair over Tailscale, your VPN or your local network.
- **Your phone in control.** The iPhone and Android apps pair with your nodes. Follow and direct the work from anywhere.
- **Learns from you.** Your feedback becomes better skills, and follow-up work goes back to the team that has the context.
- **Local-first and open source.** Choose the runtime and model for each agent: AutoByteus with local or cloud models, Codex, Claude Agent SDK, Antigravity CLI, Grok Build or DeepSeek Harness.

## Watch the demo

[![Watch the AutoByteus demo on YouTube](https://img.youtube.com/vi/_z7Scq7XDmc/hqdefault.jpg)](https://www.youtube.com/watch?v=_z7Scq7XDmc)

## Repositories

- **[autobyteus-workspace](https://github.com/AutoByteus/autobyteus-workspace)**: the source of AutoByteus: desktop app, server, phone apps and the application SDK.
- **[autobyteus-agents](https://github.com/AutoByteus/autobyteus-agents)**: ready-made agents and agent teams, including the Software Engineering Team.
- **[autobyteus-skills](https://github.com/AutoByteus/autobyteus-skills)**: skills the agents use.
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

Run teams of specialist agents for end-to-end work. Connect your computers into your own private network, where agents hand Tasks to agents on other machines, and direct it all from your phone.

**[autobyteus.com](https://autobyteus.com)** · [Desktop download](https://autobyteus.com) · [iPhone and iPad](https://apps.apple.com/app/id6777895941) · [Android APK](https://github.com/AutoByteus/autobyteus-workspace/releases/latest) · [Docker](#run-the-published-server-docker)

[picture: docs/images/readme/agent-team-run.png — same picture as the organization page]

## What you get

(the same six bullets as the organization page, word for word)

## Get AutoByteus

- **Desktop app** for macOS, Windows and Linux: [autobyteus.com](https://autobyteus.com), or the files of the [latest release](https://github.com/AutoByteus/autobyteus-workspace/releases/latest).
- **iPhone and iPad:** [AutoByteus in the App Store](https://apps.apple.com/app/id6777895941). It connects to your own AutoByteus desktop app or node; with no node yet, **Try demo** on its start screen gives a first look.
- **Android:** the APK in the [latest release](https://github.com/AutoByteus/autobyteus-workspace/releases/latest).
- **Docker node:** see [Run The Published Server Docker](#run-the-published-server-docker) below.

## For developers

This repository is the AutoByteus monorepo: the desktop app, the server, the phone apps and the application SDK, all in TypeScript except the native phone wrappers.
```

Everything from today's `## Workspace projects` to `## License` follows unchanged, with the same headings (so every
existing link to a README anchor, for example TESTING.md's `#packaged-electron-apie2e-testing` and
`#local-full-stack-development`, keeps working).

Repository fields: description `AutoByteus: human-guided, self-improving agent team orchestration platform. Agent teams across your own nodes, on your private network, directed from your phone.`; website `https://autobyteus.com`; topics `ai-agents`, `agent-teams`, `multi-agent`, `agent-orchestration`, `local-first`, `self-hosted`, `desktop-app`, `tailscale`, `typescript`, `electron`.

---

## 3. Skills repository — `AutoByteus/autobyteus-skills:README.md`

New top (replaces lines 1–3: the title and "This repository contains reusable Codex skills used across AutoByteus projects."):

```markdown
# AutoByteus Skills

Reusable skills for AutoByteus agents and agent teams. Each skill is a folder with a `SKILL.md`, so Codex and other agents that read skills can use it too.

**[AutoByteus](https://autobyteus.com)** is a human-guided, self-improving agent team orchestration platform: teams of specialist agents across your own computers, on your private network, directed from your phone. Its agents use these skills. **[autobyteus.com](https://autobyteus.com)** · [Desktop download](https://autobyteus.com) · [iPhone and iPad](https://apps.apple.com/app/id6777895941) · [Android APK](https://github.com/AutoByteus/autobyteus-workspace/releases/latest) · [Docker](https://github.com/AutoByteus/autobyteus-workspace#run-the-published-server-docker)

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
