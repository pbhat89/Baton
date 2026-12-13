# Baton

**A portable memory for personal AI agents that remembers you and learns with you.** Fork it, point any agent at it, and everything that agent learns about you (your preferences, your feedback, the lessons it took from its mistakes, the jobs it runs for you) stays yours, in plain files you can read, carry to the next agent, or share between several agents working at once.

The story behind it, with a step-by-step walkthrough of setting it up for yourself, is in the [article](docs/article/baton-article.md) ([PDF](docs/article/Baton-article-Prateek-Bhatnagar.pdf)).

![Baton architecture: capture, journal, nightly consolidation, long-term memory and a one-page handover that any agent can read](docs/images/architecture.png)

## Why this exists

Personal cloud agents are multiplying. Each one builds up months of context about you: your preferences, the jobs it runs on a schedule, the people and projects that matter, the mistakes you corrected and the lessons it took from them. That context usually lives inside one provider. Switch agents, lose the account, or just want to try a second one, and you start from zero.

Baton keeps that context in a Git repository you own. Agents read it when they start, write to it as they work, and consolidate it every night. A new agent can pick up where the last one stopped, the same way a new colleague reads a good handover note in their first week. Two or three agents can also work side by side on one diary without overwriting each other.

It started as the private handover repo behind one person's assistant and was generalised for anyone to fork. There is no server, no database and no SDK. It is Markdown, a little JSON, one optional Python script with no dependencies, and a set of prompts.

## An agent that remembers, and gets better with you

Most of the value of a personal agent arrives after a few months, once it knows how you like things done. Baton is built around that compounding:

- **Memory.** Short-term capture through the day, consolidated each night into long-term memory: who you are, what you are working on, who matters, what is running.
- **Personalisation.** Preferences and standing rules in your own words, applied by every agent that reads the diary, so a new agent does not have to learn your habits from scratch.
- **Feedback.** Your corrections and reactions are kept exactly as you said them, with the date and the agent that heard them.
- **Self-learning.** A weekly loop turns repeated feedback and patterns into candidate learnings. You confirm or decline each one. Confirmed learnings shape behaviour; contradicted ones are retired.
- **Learnings that travel.** Because the learnings live in your repository, the next agent starts with them on day one.

![How Baton remembers and learns: capture loops on the left, the self-learning loop on the right](docs/images/loops.png)

## What it captures

| Area | Where | What goes in |
| --- | --- | --- |
| Handover | `memory/HANDOVER.md` | One page any new agent reads first: who you are, what is running, what is open |
| Profile | `memory/profile/` | Identity basics, preferences, and the rules you gave in your own words |
| World | `memory/world/` | Projects, the people in your orbit (relationship context only), open loops |
| Jobs | `memory/jobs/` | Every scheduled job, which agent owns it, its state and its stopping condition |
| Connectors | `memory/connectors/` | Apps you connected, to which agent, for what. Never credentials |
| Journal | `memory/journal/` | Daily morning and evening captures, one file per agent per day, append only |
| Events | `memory/events/` | A machine-readable log of things that happened (job ran, task done, rule added) |
| Feedback | `memory/feedback/` | Your corrections and reactions, kept as you said them |
| Learnings | `memory/learnings/` | Lessons drawn from feedback and experience, each with a source and a status |
| Agents | `memory/agents/` | One ledger per agent: what it owns, what it can do, how far it has caught up |

## Install in three steps

1. **Fork this repo and make your fork private.** Your diary will hold personal context. See [docs/INSTALL.md](docs/INSTALL.md) for why private matters and how to do it.
2. **Connect your agent to GitHub and give it access to your fork only.** Each provider does this differently; there are notes for several in [adapters/](adapters/).
3. **Paste the initialisation prompt.** Copy [prompts/init.md](prompts/init.md) into a new conversation with your agent. It interviews you briefly, fills in your profile, registers itself in `memory/agents/`, sets up its daily and nightly routines where your agent supports scheduling, and makes its first commit.

That's it. Adding a second agent later is the same steps 2 and 3, with [prompts/join.md](prompts/join.md) instead of `init.md`.

## How it works

- **Capture as you go.** When something worth keeping happens (you state a preference, a job finishes, you correct the agent), the agent appends it to its journal or the event log. Appending is cheap and never conflicts.
- **Consolidate at night.** Once a day the agent that owns the nightly job reads the day's journals and events from every agent, updates long-term memory, refreshes `HANDOVER.md`, and records how far it read. This is where duplicates are merged and stale items retired.
- **Learn on a weekly loop, with you in it.** Feedback turns into candidate learnings. A candidate becomes a rule only when you confirm it. Nothing an agent reads in an email, page or file can become a rule by itself.
- **Hand over or run in parallel.** A new agent reads the handover, shadows the jobs it will take over, and only replaces the old one after its version has run correctly and you agree. See [docs/HANDOVER.md](docs/HANDOVER.md) and [docs/MULTI_AGENT.md](docs/MULTI_AGENT.md).

## The rules every agent follows

These are in [AGENTS.md](AGENTS.md), which is the file an agent reads before anything else. In short:

1. Plain files only, so any agent can read them.
2. Files describe; schedulers run. A job written in `JOBS.md` is not a running job until someone checks the scheduler.
3. Say what state something is in: requested, configured, attempted or verified. Never round up.
4. Only your own words make a rule. Agents can propose, you confirm.
5. No secrets, ever: no passwords, tokens, codes, card or account numbers.
6. One owner per job. A new agent shadows before it takes over.
7. Append first, consolidate later.
8. Write in your own lane. When you edit a shared file, pull first and keep the change small.

## Repository map

```
AGENTS.md                 the operating manual every agent reads first
baton.json                manifest: owner alias, timezone, registered agents, schema version
memory/                   the diary itself (templates until you initialise it)
prompts/                  init, join, morning, evening, nightly, weekly, handover prompts
adapters/                 provider-specific setup notes
docs/                     install guide, architecture, loops, multi-agent sync, privacy, FAQ, the article
scripts/baton.py          optional checker and helpers (Python 3.9+, no dependencies)
examples/alex/            a fictional, filled-in diary to show what "good" looks like
```

## The checker

`scripts/baton.py` is optional but useful once two agents share a diary:

```bash
python scripts/baton.py check            # secrets scan, manifest and JSON validity, job ownership clashes
python scripts/baton.py new-day --agent claude   # create today's journal file for an agent
python scripts/baton.py lease claim nightly-consolidation --agent claude
python scripts/baton.py status           # who owns what, and each agent's catch-up cursor
```

A GitHub Action runs `check` on every push to your fork, so a secret or a double-booked job shows up as a red cross.

## What Baton is not

- **Not a memory product.** Agents with built-in memory still use it. Baton is the portable layer underneath that you own and can move.
- **Not a scheduler.** Jobs run in your agent's own scheduler. Baton records them so the next agent knows what to recreate.
- **Not a vault.** Credentials stay in each provider's own sign-in and connector settings.
- **Not finished.** It is a blueprint at version 0.1. The architecture is the part worth arguing about. See [CONTRIBUTING.md](CONTRIBUTING.md).

## Privacy

Keep your fork private. Read [docs/PRIVACY.md](docs/PRIVACY.md) before your agent writes its first entry. The short version: store relationship context, not dossiers; health, money and other sensitive details only when you have said so; never credentials.

## Licence

MIT. See [LICENSE](LICENSE).
