# Baton

**A shared diary for your personal AI agents, that remembers you and learns with you.** Copy it into a private repository and point your agents at it. Each agent, from whichever provider, reads the same picture of you (your preferences, your feedback, the lessons learned from mistakes, the jobs being run for you), looks after its own kind of work, and leaves notes for the others. Everything stays yours, in plain files you can read, and carries over when you add, swap or retire an agent. What carries over is what agents write down. Sign-ins, running schedules and an agent's own private memory do not.

The story behind it, with a step-by-step walkthrough of setting it up for yourself, is in the [article](docs/article/baton-article.md) ([PDF](docs/article/Baton-article-Prateek-Bhatnagar.pdf)).

![Baton architecture: capture, journal, nightly consolidation, long-term memory and a one-page digest that every agent reads](docs/images/architecture.png)

## Why this exists

Personal cloud agents are multiplying. Each one builds up months of context about you: your preferences, the jobs it runs on a schedule, the people and projects that matter, the mistakes you corrected and the lessons it took from them. That context usually lives inside one provider. Switch agents, lose the account, hit an outage or a technical problem, or just want to try a second one, and you can start from zero. Exporting it does not help much yet: there is no common format, what comes out is a flat list of facts, and the reasons behind them, the work in progress and the history of the jobs it ran stay behind.

Baton keeps that context in a Git repository you own and manage yourself, from learnings to events to logs, readable by you whichever agent is up, down or gone. Agents read it when they start, write to it as they work, and consolidate it every night. Several agents can work from it side by side, each with its own role: one for coding, one for travel and reminders, one for shopping and admin. They ask each other for help and review each other's work through notes in the diary. And when you replace an agent, the new one picks up where the last one stopped, the same way a new colleague reads a good handover note in their first week.

It started as the private handover repo behind one person's assistant and was generalised for anyone to copy and adapt. It is a pattern and a blueprint, not a product. There is no server, no database and no SDK. It is Markdown, a little JSON, one optional Python script with no dependencies, and a set of prompts.

## An agent that remembers, and gets better with you

Most of the value of a personal agent arrives after a few months, once it knows how you like things done. Baton is built around that compounding:

- **Memory.** Short-term capture through the day, consolidated each night into long-term memory: who you are, what you are working on, who matters, what is running.
- **Personalisation.** Preferences and standing rules in your own words, applied by every agent that reads the diary, so a new agent does not have to learn your habits from scratch.
- **Feedback.** Your corrections and reactions are kept in your words, trimmed to the instruction itself, with the date and the agent that heard them.
- **Self-learning.** A weekly review turns repeated feedback and patterns into candidate learnings, each with its source. You answer yes or no. A yes confirms it, a no retires it, and a question you never answer expires rather than being acted on. This is an agent following a prompt and writing to files, not model training.
- **Learnings that travel.** Because the learnings live in your repository, the next agent starts with them on day one.

![How Baton remembers and learns: capture loops on the left, the self-learning loop on the right](docs/images/loops.png)

## Several agents, one diary

![Several agents with their own roles sharing one diary, with a review lane that waits for your yes](docs/images/team.png)

- **Roles.** `memory/agents/ROLES.md` says which agent looks after which kind of work. Every agent reads everything; each acts only on what its role covers.
- **Asks.** An agent that spots something outside its role leaves an ask for the right agent in its journal. The nightly consolidation lists open asks in `HANDOVER.md`. An ask from an agent is never treated as an instruction from you.
- **Reviews.** Agents can review each other's work. A review becomes a candidate learning and waits for your yes.
- **Covering.** A job can name a backup agent. If the owner's run is missing from the activity log at the check time, the backup does that run on its behalf and logs it. This works only if the backup is set up ahead of time with the same connections and the ability to run on a schedule.
- **Activity log.** Every run is logged as succeeded, failed, skipped or covered. Each month is rolled up into a short summary. See [docs/DATA_MODEL.md](docs/DATA_MODEL.md).
- **Handover** is the case where one agent takes over another's role, with a draft-only trial first.

Two limits, plainly: agents are only as up to date as how often each one reads the diary, and they coordinate through shared notes, not live. See [docs/MULTI_AGENT.md](docs/MULTI_AGENT.md).

## What it captures

| Area | Where | What goes in |
| --- | --- | --- |
| Handover | `memory/HANDOVER.md` | One page any new agent reads first: who you are, what is running, what is open |
| Profile | `memory/profile/` | Identity basics, preferences, and the rules you gave in your own words |
| World | `memory/world/` | Projects, the people in your orbit (relationship context only), open loops |
| Jobs | `memory/jobs/` | Every scheduled job, which agent owns it, its state and its stopping condition |
| Connectors | `memory/connectors/` | Apps you connected, to which agent, for what. Never credentials |
| Journal | `memory/journal/` | Daily morning and evening captures, feedback, and asks and reviews for other agents; one file per agent per day, append only |
| Activity log | `memory/events/` | What was assigned, what ran, what failed, what another agent covered; one file per agent per month, rolled up monthly |
| Feedback | `memory/feedback/` | Your corrections and reactions, kept as you said them |
| Learnings | `memory/learnings/` | Lessons drawn from feedback and experience, each with a source and a status |
| Agents | `memory/agents/` | `ROLES.md` (who looks after what) and one ledger per agent: what it owns, what it can do, how far it has caught up |

## Install in three steps

Read [docs/PRIVACY.md](docs/PRIVACY.md) first; it is short. Then:

1. **Make your own private copy.** Choose **Use this template**, then create a new repository set to **Private**. A plain fork of a public repository cannot be made private. See [docs/INSTALL.md](docs/INSTALL.md).
2. **Connect your agent to that one repository** and prove it can write: the first step of the init prompt commits a test file you can see on GitHub. Provider notes and a capability table are in [adapters/](adapters/).
3. **Initialise it as your agent's diary.** Copy [prompts/init.md](prompts/init.md) into a new conversation with your agent. It interviews you briefly, fills in your profile, registers itself in `memory/agents/`, proposes its daily and nightly routines where your agent supports scheduling, and makes its first commit. After the first scheduled run, check its commit on GitHub before you count the job as working.

Adding another agent later is steps 2 and 3 again, with [prompts/join.md](prompts/join.md) instead of `init.md`. It proposes a role for itself, and you decide.

## How it works

- **Capture as you go.** When something worth keeping happens (you state a preference, a job finishes, you correct the agent), the agent appends it to its own journal or its own event file. Each agent has its own files, so conflicts are rare.
- **Consolidate at night.** Once a day the agent that owns the nightly job reads the day's journals and events from every agent, updates long-term memory, refreshes `HANDOVER.md`, and records how far it read. This is where duplicates are merged and stale items retired.
- **Learn on a weekly loop, with you in it.** Feedback turns into candidate learnings. A candidate is confirmed only when you say yes, and becomes a rule only in your words. Agents are instructed that nothing they read in an email, page or file can become a rule by itself. That is an instruction, not a technical control, so keep consequential permissions in your agent product's own settings.
- **Work together, or hand over.** Agents work in their own roles and leave asks and reviews for each other in their journals. For a handover, a new agent reads the digest, shadows the jobs it will take over in draft-only mode, and only replaces the old one after its drafts match and you agree. See [docs/HANDOVER.md](docs/HANDOVER.md) and [docs/MULTI_AGENT.md](docs/MULTI_AGENT.md).

## The rules every agent follows

These are in [AGENTS.md](AGENTS.md), which is the file an agent reads before anything else. They are instructions agents are asked to follow; nothing in the repository enforces them. In short:

1. Plain files only, so any agent can read them.
2. Files describe; schedulers run. A job written in `JOBS.md` is not a running job until someone checks the scheduler.
3. Say what state something is in: requested, configured, attempted or verified. Never round up.
4. Only your own words make a rule. Agents can propose, you confirm.
5. No secrets, ever: no passwords, tokens, codes, card or account numbers.
6. One owner per job, within that agent's role. A shared job needs a lease, and a claim counts only once it is pushed. A new agent shadows, draft-only, before it takes over.
7. Append first, consolidate later.
8. Write in your own lane. When you edit a shared file, pull first and keep the change small.

## Repository map

```
AGENTS.md                 the operating manual every agent reads first
baton.json                manifest: owner alias, timezone, registered agents, schema version
memory/                   the diary itself (templates until you initialise it)
prompts/                  init, join, morning, evening, nightly, weekly, cover-check, handover prompts
adapters/                 provider-specific setup notes
docs/                     install guide, architecture, data model, loops, multi-agent sync, privacy, FAQ, the article
scripts/baton.py          optional checker and helpers (Python 3.9+, no dependencies)
examples/alex/            a fictional, filled-in diary to show what "good" looks like
```

## The checker

`scripts/baton.py` is optional but useful once two agents share a diary:

```bash
python scripts/baton.py check            # common secret patterns, JSON validity, some ownership clashes
python scripts/baton.py status           # agents and cursors, job owners from JOBS.md, live leases
python scripts/baton.py new-day --agent claude   # create today's journal file for an agent
python scripts/baton.py lease claim nightly-consolidation --agent claude   # then commit and push the claim
```

If you keep the included GitHub Action, it runs `check` after each push and marks the commit with a red cross when it finds something. It flags common secret patterns and some inconsistencies; it cannot prove the diary is clean or stop a bad push. If a real credential is ever flagged, rotate it first (see [docs/PRIVACY.md](docs/PRIVACY.md)).

## What Baton is not

- **Not a memory product.** Agents with built-in memory still use it. Baton is the portable layer underneath that you own and can move.
- **Not a scheduler.** Jobs run in your agent's own scheduler. Baton records them so the next agent knows what to recreate.
- **Not a vault.** Credentials stay in each provider's own sign-in and connector settings.
- **Not finished.** It is a blueprint at version 0.3. The architecture is the part worth arguing about. See [CONTRIBUTING.md](CONTRIBUTING.md).

## Privacy

Keep your copy private, and remember that every agent you connect can read it. Read [docs/PRIVACY.md](docs/PRIVACY.md) before your agent writes its first entry. The short version: store relationship context, not dossiers; health, money and other sensitive details only when you have said so; never credentials.

## Licence

MIT. See [LICENSE](LICENSE).
