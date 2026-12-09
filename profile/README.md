<p align="center">
  <img src="images/autobyteus-icon.svg" width="72" alt="AutoByteus logo">
</p>

<h1 align="center">AutoByteus</h1>

<p align="center"><strong>Human-Guided, Self-Improving Agent Team Orchestration Platform</strong></p>

Run teams of specialist agents for end-to-end work, on your own computers. You guide the work; your feedback becomes better skills.

**[autobyteus.com](https://autobyteus.com)** · [Desktop download](https://autobyteus.com) · [iPhone and iPad](https://apps.apple.com/app/id6777895941) · [Android APK](https://github.com/AutoByteus/autobyteus-workspace/releases/latest) · [Docker](https://github.com/AutoByteus/autobyteus-workspace#run-the-published-server-docker)

![An agent team working on a Task in the AutoByteus desktop app](images/agent-team-run.png)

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
