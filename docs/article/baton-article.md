<!--
Title: Baton: A Portable Memory for Personal AI Agents
Subtitle: How my own agent's handover diary became an open blueprint, so what an agent learns about you can move with you, or be shared by several agents at once
Tags: AI Agents, Personal AI, Agent Memory, Open Source, GitHub, Agentic AI
Images (all Image by Author, generated with matplotlib; source in the repo at docs/images/src/make_diagrams.py):
  - ../images/cover.png, hero
  - ../images/silos.png, memory per provider vs a diary you own
  - ../images/architecture.png, capture, journal, consolidation, long-term memory, digest
  - ../images/loops.png, capture loops and the self-learning loop
  - ../images/multi-agent.png, lanes, leases and the six-step write
  - ../images/handover.png, the five-stage handover
  - ../images/install.png, three install steps
Repo link: https://github.com/pbhat89/baton
-->

# Baton: A Portable Memory for Personal AI Agents

*How my own agent's handover diary became an open blueprint, so what an agent learns about you can move with you, or be shared by several agents at once.*

<p class="by">Prateek Bhatnagar · December 2026</p>

![Baton cover: three agents passing one notebook](../images/cover.png)
*Image by Author*

For the last couple of months I have been running a personal agent. It prepares my morning briefing, keeps an eye on things I asked it to watch, reminds me of what I would otherwise forget, and slowly learns how I like things done. Early on I lost the full history of an earlier assistant after an account change, and with it weeks of context I had built up without thinking about it. That was the itch. From then on I asked the agent to keep a private GitHub repository as its handover file: what it knows about me, what it runs, what is still open, updated every night.

A few weeks later I added a second agent from a different provider to work alongside the first. Both now read and write the same repository. Somewhere in that process it became clear the repository was the most valuable part of the setup, more than either agent. So I took the design, stripped out everything personal, improved the parts that had caused me trouble, and turned it into an open framework anyone can fork. I called it **Baton**, after the thing a relay runner hands to the next one.

The remarks below are my personal take basis running this setup daily across two providers. There is no promotion of any provider here, and the framework is free to fork and change.

## Why memory is the part that matters

A new personal cloud agent seems to arrive every few weeks, from the big labs and from startups. That is good news for us as users. It also means most of us will not stay with one agent for years. We will try a new one, keep two for different jobs, or move when a better one comes along.

The problem is where the value of a personal agent sits. On day one it is a capable stranger. After three months it knows your preferences, the people who matter, the jobs it runs for you, and the twenty small corrections you gave it along the way. That compounding is the product, and today it mostly lives inside one provider. Switch, and you start again from zero.

![Today each provider keeps its own silo; with Baton the memory lives in a repository you own](../images/silos.png)
*Image by Author*

I think of it the way a job handover works. A good person leaving a role writes things down, the new joiner reads it and asks questions, and for a couple of weeks both are around. Nobody expects the new joiner to rediscover everything. Agents deserve the same, and so do we.

## What I wanted from it

Before building anything I wrote down what the repository had to do, mostly from what had gone wrong in my own setup.

1. **I own it.** Plain files in a repository under my account, not a feature of any one product.
2. **Readable on a phone.** If an agent writes something wrong about me, I should be able to fix it with one edit while standing in a queue.
3. **Any agent can use it.** No SDK, no server. If an agent can read and write GitHub, it can join. If it cannot, I can paste files in and out.
4. **It remembers and learns.** Memory that gets better with feedback, with me as the one who confirms what it learned.
5. **Several agents can share it without clashing.** This one came straight from experience: the most common failure I had was two agents doing the same job twice.
6. **No secrets, ever.** No passwords, codes or account numbers in the files, whatever happens.

## A primer

A handful of terms carry the rest of the article.

- **Journal.** Short-term capture. One file per agent per day, append only, so two agents never write to the same file.
- **Consolidation.** Once a day, one agent reads everything captured since it last looked and updates long-term memory. Capture all day, sort at night.
- **Handover digest.** `HANDOVER.md`, a single page rewritten every night. The first thing any agent reads.
- **Provenance tags.** Every durable line says where it came from: `[stated]` by me, `[inferred]` by an agent, or `[verified]` at its source, with a date.
- **Lease.** A short claim on a shared job ("I am running tonight's consolidation until midnight") so two agents never run it at once.
- **Shadowing.** A new agent runs its own copy of a job alongside the original, until I agree to switch.

## The architecture

![Baton architecture: capture, short-term journal, consolidation, long-term memory and the one-page digest](../images/architecture.png)
*Image by Author*

There are five stages, from left to right.

**Capture.** Four sources feed the diary: conversations with me, the apps an agent is connected to (calendar, mail, trackers), events such as a job running or failing, and my feedback. Agents record what matters about each, a deadline or a decision, not the raw content of my mail.

**Short-term.** Capture goes into the journal and in a monthly event log, one JSON line per event. Both are append only. This is the main reason several agents can share a diary safely, because appends to different files, or different lines, merge cleanly in Git.

**Consolidate.** Once a day the agent holding the consolidation lease reads everything since its cursor (the last commit it fully read), merges duplicates, retires stale items, and makes small edits to long-term memory. It is the only routine writer of shared files, which keeps conflicts rare.

**Long-term memory.** Five folders that change at different speeds. Profile and rules (who I am, how I like things done, standing rules in my own words). World (projects, people as relationship context only, open loops). Jobs and leases (every scheduled job, one owner each, with a status word). Connectors (which app is connected to which agent, never credentials). Learnings (what agents learned from feedback, each with its source and status).

**Digest.** `HANDOVER.md` is the answer to "I am new here, what do I need to know?" It fits on one screen, and everything else is one link away.

Each agent also keeps a ledger: what it can do, which jobs it owns or shadows, and its catch-up cursor. The cursor is what makes catch-up cheap, since an agent only reads what changed since then.

## How it remembers and learns

This is the part I care about most, and where I spent the most time.

![The capture loops on the left and the self-learning loop on the right](../images/loops.png)
*Image by Author*

Four loops keep memory current. On-event capture appends as things happen. A daily capture plans the morning and logs the evening. The nightly consolidation turns raw capture into memory. A weekly review is where feedback becomes learning. All of them are quiet by default: an agent messages me only when something needs me, a failure, a decision or a deadline. A "nothing changed" message is not a message.

Personalisation sits in the profile. Preferences and rules are written in my own words and tagged with the date I said them, and every agent that reads the diary applies them. A new agent does not need three weeks to work out that I do not want promotional suggestions, because the line is already there, quoted.

Feedback is kept verbatim in its own file, with the date and the agent that heard it. That sounds minor. In practice it is the raw material for everything else, and keeping my exact words stops an agent from slowly paraphrasing my preference into something I never said.

The self-learning loop runs weekly:

1. The agent reads the last seven days of feedback, journals and events and looks for patterns: the same correction twice, a job that keeps failing, a preference I keep restating.
2. Each pattern becomes a **candidate** learning, with links to the lines it came from. If it cannot point to a source, it is not a learning.
3. I get at most three yes or no questions. For example, in the fictional diary that ships with the repo: "You skipped the planned run on the last three Tuesday evenings. Should I plan Tuesdays as rest days?"
4. A yes makes it **confirmed**. If I state it as a standing rule, it goes into the rules file in my words.
5. Learnings that later behaviour contradicts are **retired**. People change, and a memory that never forgets slowly becomes wrong.

The gate is deliberate. An agent that rewrites its own instructions adapts faster, and I did consider it. The trade-off is safety. Agents read email, web pages and shared documents, and any of those can contain text that looks like an instruction. In Baton nothing an agent reads can become a rule, a job or a learning by itself. Only my own words can. In my view that one constraint matters more than any other design choice in the repo.

> **Open debate:** where should the line sit? An agent that asks about everything is tiring, and one that asks about nothing is risky. I have settled on "agents propose, I confirm" for learnings and rules, and full freedom for capture. I am not sure it is the right line for everyone.

## Running several agents at once

![Agents write in their own lanes, one consolidator edits shared memory, and a lease guards shared jobs](../images/multi-agent.png)
*Image by Author*

Running two agents in parallel taught me most of the rules in this section, usually by getting them wrong first.

Each agent writes freely only in its own lanes: its journal file for the day and its ledger. The event log and feedback file are shared but append only. Everything else is shared memory, edited routinely by the consolidating agent and otherwise only for small, urgent fixes. Every write follows the same six steps: pull, read since your cursor, write in your lane, commit with your agent name as the prefix, push (and if the push is rejected, pull and redo the small change), then move your cursor.

Shared jobs use leases. Git is not a lock server, so two agents could in theory claim the same job within seconds of each other. The second push is rejected, re-reads the lease file, sees the other claim and stands down. For a job that runs once a night that is enough. For agents coordinating second by second, it would not be.

When two agents record different facts, the consolidator keeps both with their sources and adds the question to the digest. It does not pick a winner. I settle it, and my answer becomes the stated fact.

Two status rules came directly from my own setup, and I would keep them even if I dropped everything else. First, files describe and schedulers run. A job written in `JOBS.md` is documentation, and an agent has to check the real scheduler before it claims anything is running. Second, every job and task carries one of a few honest status words: requested, configured, attempted or verified. "I set it up" and "I saw it run" are different claims, and the difference showed up more often than I expected.

## Handing over

![Prepare, join, reconnect, shadow, cut over](../images/handover.png)
*Image by Author*

A handover has five stages. The leaving agent prepares: a full consolidation, the exact state of every job it owns, and notes to its successor. The new agent joins, reads the diary and summarises back what it understood, and I correct it. Apps are reconnected on the new provider, because sign-ins never transfer. For each job it will take over, the new agent shadows the original and records the results. When the two match for a few runs and I agree, it becomes the owner of record and I switch the old job off.

What carries over is everything written down: preferences, rules, learnings, projects, people, job definitions and their history. What does not is sign-ins, running jobs, and anything an agent kept only in its own memory. The diary is only as good as the nightly consolidation that fills it.

## Getting started: setting it up for yourself

![Copy and make private, connect your agent, paste the init prompt](../images/install.png)
*Image by Author*

You need three things: a GitHub account, a personal agent that can read and write a GitHub repository (through a connector, an app or a coding environment), and ideally an agent that can run scheduled tasks. Without scheduling it still works; the agent simply captures at the end of each conversation instead of on a timer. The first agent takes about fifteen minutes to set up, and each one after that about five.

### 1. Make your own private copy

On the [Baton repository](https://github.com/pbhat89/baton), choose **Use this template**, then **Create a new repository**. Give it any name you like and set it to **Private**.

I'd avoid a plain fork here. GitHub does not let you make a fork of a public repository private, and this repository is going to hold things about you. If you want to pull future template updates, the install guide in the repo shows how to keep a fork for updates and a separate private copy for your diary.

### 2. Connect your agent to that one repository

Use your agent's own GitHub connection and give it read and write access to your private copy only, not to everything in your account. Then test it with a harmless read: ask it for the first line of `AGENTS.md`. If it can answer, it can see the diary.

The `adapters/` folder has short notes for Claude and ChatGPT, which I use every day, a Gemini page marked untested, and a **paste mode** for any agent that cannot reach GitHub. In paste mode you copy the files it needs into the conversation, and it hands you back the text to commit.

### 3. Initialise it as your agent's diary

Open `prompts/init.md`, replace the repository placeholder with yours, and paste it into a new conversation. The agent then:

- reads the operating manual, `AGENTS.md`, which tells it where to write, how to sync and what never goes in the repo;
- asks you a few questions to fill `memory/profile/`, and lists what it already remembers about you so you choose what to copy across;
- records its own capabilities and connected apps in its ledger under `memory/agents/`;
- proposes a schedule for the four core jobs (morning plan, evening log, nightly consolidation, weekly review) and creates them only after you agree;
- writes the first `HANDOVER.md` and makes its first commit.

Afterwards, open the repo on GitHub and read what it wrote. This is the most useful five minutes of the whole setup. If anything in your profile is wrong, tell the agent; that correction is your first piece of feedback.

### A normal day with it

Once it is running, there is not much to do on your side.

- **Morning:** the agent reads the handover, open loops and yesterday's journals, and writes today's plan in its own journal file. It only messages you if something needs you today.
- **During the day:** you talk to your agent as you normally would. When you say "remember that I prefer X" or "don't do that again", it goes into `memory/feedback/`.
- **Evening:** it logs what happened, what changed and what is still open.
- **Night:** one agent, holding the lease for the job, reads every agent's notes since its last cursor, updates long-term memory and refreshes `HANDOVER.md`.
- **Weekly:** it looks for patterns across the week's feedback and journals, and asks you about at most three candidate learnings, each as a yes or no question ("You moved three meetings off Friday afternoons. Should I keep them clear?"). A yes makes it a confirmed learning, and a standing rule if you say so in your own words. A no retires it, with a note why.

That weekly yes or no is the whole self-learning loop from your side. It takes a couple of minutes, and it is the reason the agent's rules stay readable.

### Adding a second agent, or switching

Repeat step 2 for the new agent, then paste `prompts/join.md` instead of the init prompt. It reads the diary, tells you in a few lines what it understood (so you can correct it), and asks which jobs it should take on. For any job another agent already runs, it shadows first: it runs the same job without acting and you compare. When you are happy, the old agent releases the lease and the new one claims it. To retire an agent completely, paste `prompts/handover-out.md` into it.

### An optional safety net

The repo ships a small checker with no dependencies, which a GitHub Action also runs on every push:

```bash
python scripts/baton.py check     # secrets scan, JSON validity, one owner per job, lease clashes
python scripts/baton.py status    # who owns what, and each agent's catch-up cursor
python scripts/baton.py lease claim nightly-consolidation --agent claude
```

It is deliberately conservative. A false positive costs a glance; a token in a commit costs a lot more.

If you want to see what a filled diary looks like before you start, `examples/alex/` is a fictional one with two agents, a confirmed learning, a candidate learning and a job being shadowed.

## Trade-offs, and when not to use it

**Git over a database.** Every change is versioned, attributed and reversible, and any agent with GitHub access can use it. The cost is latency in minutes, and no real locking. Right for a personal diary, wrong for agents that need to coordinate in real time.

**Prompt discipline varies.** Baton relies on agents following `AGENTS.md`. Some follow it closely; some drift after a long session. The checker catches the mechanical mistakes, not the judgement ones, and you still need to skim the digest now and then.

**Scheduling is uneven.** Not every agent can schedule, and not every scheduled run can reach GitHub. In my own setup one scheduled job could not open the repository directly, so it only sends a short signal to a task that can. It works, but it is a workaround, and I have written it down as one.

**Concentrated risk.** A diary of your life in one place is a target. Keep it private, give each agent access to that repository only, and leave health, money and similar details out unless you have a reason to keep them. Remember that Git history keeps what you delete unless you rewrite it.

**One person only.** It is not designed for a team. A team version would need privacy boundaries between people, which this does not have.

> **Food for thought:** tools have started to converge on shared protocols for how agents call them. Memory has not. Should there be an open, portable format for what an agent knows about you, the way there is for contacts or calendars? And when an agent infers something about you that you never said, who owns that inference?

## Concluding remark and Learnings

The real value for me was not the multi-agent part, even though that is the shiny bit. It was being forced to write down, every night, what is true and what is only assumed. A few specific learnings from running this:

1. **Status words keep everyone honest.** Requested, configured, attempted and verified are different states, and an agent that rounds up will eventually tell you something ran when it did not.
2. **Files describe, schedulers run.** A job in a document is not a job. Check the scheduler.
3. **Keep the owner gate on learning.** It is slower, and it is the reason an email cannot rewrite your agent's rules.
4. **One owner per job.** Parallel work is fine; parallel duplicates are what annoyed me most.
5. **Write it down or lose it.** Anything an agent keeps only in its own memory leaves with it.

Future enhancements I am thinking about: an optional search index for large diaries, with the files staying the source of truth; a tested adapter for more agents; and a cleaner way to share a learning between two people without sharing the diary. While this is what I follow, build your own version that works for you, and if you find a better way to do any part of it, I would like to hear about it.

## References

[1] Baton repository. https://github.com/pbhat89/baton

[2] P. Bhatnagar, "A Simple Blueprint for Building Software with Agentic Coding", AI Data Philosophy. https://aidataphilosophy.substack.com/p/a-simple-blueprint-for-building-software

[3] P. Bhatnagar, "Loop engineering: Three loop designs to make an Underwriting Agent get better overtime", AI Data Philosophy. https://aidataphilosophy.substack.com/p/loop-engineering-three-loop-designs

