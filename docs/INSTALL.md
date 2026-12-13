# Install guide

Read [PRIVACY.md](PRIVACY.md) first. It is short, and it explains what a private repository does and does not protect. If you want a dry run, do all of this with the fictional `examples/alex/` content or a few harmless preferences before you add anything real.

![Three steps: make a private copy, connect your agent to GitHub, paste the initialisation prompt](images/install.png)

## Before you start

- A GitHub account.
- A personal agent that can read and write a GitHub repository, either through a GitHub connector or app, or through a coding environment it controls. If yours cannot, use paste mode (see [adapters/any-agent.md](../adapters/any-agent.md)).
- Ideally, an agent that can run scheduled tasks. Without scheduling, Baton still works; the agent captures at the end of each session instead of on a timer.

## Step 1. Make a private copy

Your diary will hold personal context, so it should not be public.

GitHub does not let you change the visibility of a fork of a public repository. So the cleanest route is to create a private copy instead of a fork:

1. On this repository's page, choose **Use this template** and then **Create a new repository**, or use **Import repository** with this repository's URL.
2. Give it any name (it does not have to be "baton"), set it to **Private**, and create it.

If you prefer to fork so you can pull future template updates, fork it, then create a new private repository and push your fork's contents there. Keep the public fork empty of personal data.

## Step 2. Connect your agent to your private copy

Use your agent's own GitHub connection and give it access to this one repository only, with read and write permission. Provider notes:

- [Claude](../adapters/claude.md)
- [ChatGPT](../adapters/chatgpt.md)
- [Gemini](../adapters/gemini.md)
- [Any other agent, or no GitHub access (paste mode)](../adapters/any-agent.md)

Prove it can write, not just read. The first step of the init prompt asks the agent to commit a small test file containing a phrase you choose. Check on GitHub that the commit arrived with that phrase, then let the agent delete it. A read in conversation does not prove the agent can write, and does not prove a scheduled run can reach the repository.

## Step 3. Initialise

Open [prompts/init.md](../prompts/init.md), replace the repository placeholder, and paste it into a new conversation. The agent will:

- read the operating manual,
- ask you a few questions to fill your profile,
- record its own capabilities and connected apps,
- propose a schedule for the morning, evening, nightly and weekly jobs, and create them only after you agree, marked `configured`,
- write the first `HANDOVER.md` and commit.

Then check one thing the agent cannot check for you: after the first scheduled run, open the repository and look for that run's commit. Only then is the job `verified`. Scheduled runs sometimes have different access from conversations.

## Adding another agent

Repeat step 2 for the new agent, then paste [prompts/join.md](../prompts/join.md). It reads the diary, summarises what it understood so you can correct it, and asks which jobs it should take on. For jobs that another agent already runs, it shadows first. See [MULTI_AGENT.md](MULTI_AGENT.md) and [HANDOVER.md](HANDOVER.md).

## Optional: the checker

```bash
git clone <your private repo>
cd <your private repo>
python scripts/baton.py check
```

The included GitHub Action runs the same check on every push. If you do not want Actions on your private repository, delete `.github/workflows/check.yml`.

## Updating from the template

Template updates only touch `AGENTS.md`, `prompts/`, `docs/`, `adapters/` and `scripts/`. Your `memory/` folder is yours and is never overwritten. Read the [CHANGELOG](../CHANGELOG.md) before copying changes across, and copy them deliberately rather than merging blindly.
