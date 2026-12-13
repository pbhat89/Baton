<!--
Title: Baton: A Shared Diary for My Personal AI Agents
Subtitle: How several AI agents from different providers can work from one private GitHub repository, learn from my feedback, and hand over to each other
Tags: AI Agents, Personal AI, Agent Memory, Open Source, GitHub, Agentic AI
Images (all Image by Author, generated with matplotlib; source in the repo at docs/images/src/make_diagrams.py):
  - assets/cover.png, hero
  - assets/silos.png, what moves and what stays behind
  - assets/architecture.png, capture, per-agent files, consolidation, long-term memory, digest
  - assets/loops.png, capture loops and the self-learning loop with yes, no and no-answer branches
  - assets/team.png, several agents with roles, asks and a review lane
  - assets/multi-agent.png, own files, pushed leases and the six-step write
  - assets/handover.png, the five-stage handover with a draft-only shadow
  - assets/install.png, three install steps
Repo link: https://github.com/pbhat89/baton (release v0.3.0)
-->

# Baton: A Shared Diary for My Personal AI Agents

*How several AI agents from different providers can work from one private GitHub repository, learn from my feedback, and hand over to each other.*

<p class="by">Prateek Bhatnagar · December 2026</p>

![Baton cover: three agents passing one notebook](../images/cover.png)
*Image by Author*

For the last couple of months I have been running a personal agent. It prepares my morning briefing, keeps an eye on things I asked it to watch, and reminds me of what I would otherwise forget. Early on I lost the full history of an earlier assistant after an account change. The preferences and corrections I had given it over weeks were simply gone, and I had to explain myself again to the next one. That was the itch. From then on I asked my agent to keep a private GitHub repository as its handover file: what it knows about me, what it runs, what is still open, updated every night.

A few weeks later I added a second agent from a different provider, and both now read and write that repository. Along the way two things became clear. The repository was the part I valued most, more than either agent. And it was not really a handover file any more: it was a shared diary that every agent works from, each with its own job. So I took the design, removed everything personal, fixed the parts that had caused me trouble, and published it as an open template called **Baton**, after the thing a relay runner hands to the next one. Handing over turned out to be just one of the things you can do with it.

I built this for my own use and have run it with two agents. It is a design and a set of files, not a product, and what follows is my personal take basis that experience.

## What the diary actually looks like

Before any architecture, here is what an agent writes. These lines are from the fictional example diary in the repo, for a teacher called Alex.

The one-page digest every agent reads first:

```markdown
**Last verified refresh:** 2026-11-20 22:06 Europe/London, by claude

## Rules that always apply
- "Never confirm anything with the contractor without asking me first." [stated 2026-11-02]

## What is open
- Contractor asked on 18 Nov to move the fitting date; Alex to choose 2 or 9 Dec.
```

A line of feedback, kept in Alex's words with the date and the agent that heard it:

```markdown
- 2026-11-16 [chatgpt] meal plan: "No mushrooms, ever. Claude already knows this."
```

And the learning that came out of it, with its source and Alex's decision:

```markdown
| L1 | Meal plans should leave out mushrooms | feedback 2026-11-16 | claude | confirmed | 2026-11-17, Alex in chat |
```

That is most of the idea. Plain text, readable on a phone, and every line says where it came from: `[stated]` by the owner, `[inferred]` by an agent, or `[verified]` at its source.

## What moves, and what does not

![Without a shared diary, each provider keeps its own silo; with one, what agents write down lives in a repository you own](../images/silos.png)
*Image by Author*

I want to be precise here, because "portable memory" can promise more than it delivers. What moves to the next agent is what agents wrote down: preferences, standing rules, learnings, projects, people as relationship context, open loops, and the definitions of the jobs they run for you.

What does not move: sign-ins to your apps, the schedules running inside each provider, and anything an agent kept only in its own memory. A new agent still has to be connected to your calendar and still has to recreate its scheduled jobs. The diary tells it exactly what to recreate. It does not recreate them for it.

I think of it as a team notebook. Everyone on the team reads the same notes, each person looks after their own part, and when someone new joins, the notebook is how they catch up. Nobody expects the new joiner to rediscover everything, and nobody expects them to inherit their predecessor's building pass either.

## How it works

![Capture, per-agent files, nightly consolidation, long-term memory and the one-page digest](../images/architecture.png)
*Image by Author*

There are five stages, from left to right.

**Capture.** Four things feed the diary: conversations with me, the apps an agent is connected to (calendar, mail, task trackers), events such as a job running or failing, and my feedback. Agents record what matters, a deadline or a decision, not the raw content of my mail.

**Daily notes, one file per agent.** Each agent writes a journal file per day and an event file per month, and no other agent writes to them. My feedback goes into a section of the journal of whichever agent heard it. Because agents append only to their own files, two agents working at the same time rarely touch the same file.

**Nightly consolidation.** Once a night, one agent reads everything written since the last commit it read (its "cursor"), merges duplicates, and makes small edits to long-term memory. It is the only agent that routinely edits shared files, which keeps conflicts rare.

**Long-term memory.** Five folders that change at different speeds: profile and rules in my own words; projects, people and open loops; jobs with their owner and status; which apps are connected to which agent (never credentials); and learnings, each with its source and status.

**Digest.** `HANDOVER.md` answers "I am new here, what do I need to know?" It fits on one screen, carries the time of its last verified refresh, and links to everything else. If that time is more than 36 hours old, the morning job flags the page as stale instead of trusting it.

> **For engineers:** journals live at `memory/journal/YYYY-MM-DD/<agent>.md`, events at `memory/events/YYYY-MM/<agent>.jsonl`, and each agent's cursor in `memory/agents/<agent>.md`. Shared files are edited routinely only by the agent holding the `nightly-consolidation` lease. Nothing runs by itself: each agent's own scheduler runs the prompts in `prompts/`, and the repository only stores what they write.

## How it remembers and learns

This is the part I care about most.

![Capture loops on the left; the self-learning loop on the right with yes, no and no-answer branches](../images/loops.png)
*Image by Author*

Four loops keep memory current. Agents capture as things happen, plan in the morning and log in the evening, the nightly job consolidates, and a weekly review turns feedback into learning. All of them are quiet by default. An agent messages me only when something needs me: a failure, a decision or a deadline.

Personalisation sits in the profile. Preferences and rules are written in my words and dated, and every agent that reads the diary applies them. A new agent does not need three weeks to work out that I only want messages when something needs me, because that line is already there.

The self-learning loop runs once a week. I want to be clear about what it is: an agent following a prompt and writing to files. Nothing changes inside any model.

1. The agent reads the week's feedback, journals and events and looks for patterns: the same correction twice, a job that keeps failing, a preference I keep restating.
2. Each pattern becomes a **candidate** learning, with links to the lines it came from. No source, no candidate.
3. I get at most three yes or no questions. In the example diary: "You skipped the planned run on the last three Tuesday evenings. Should I plan Tuesdays as rest days?"
4. A yes makes it **confirmed**, with the date and where I said it. A no **retires** it. No answer leaves it as a candidate, asked once more the following week and then **expired**, which means it is never acted on.
5. A confirmed learning becomes a standing rule only if I state it as one, in my words. If later behaviour seems to contradict a learning or a rule, the agent asks me rather than retiring it quietly.

The gate is deliberate, and I want to be honest about its limits. Agents read email, web pages and shared documents, and any of those can contain text that looks like an instruction. Baton's operating manual tells every agent that nothing it reads can become a rule or a learning by itself. That is an instruction the agent follows, not a lock the repository enforces. A Git repository cannot check who approved a learning. So I treat the gate as something that narrows the risk, and I keep anything consequential, like sending messages in my name or paying for things, behind each agent product's own approval settings rather than behind this diary.

> **Open debate:** where should the line sit? An agent that asks about everything is tiring, and one that asks about nothing is risky. I have settled on "agents propose, I confirm" for learnings and rules, and freedom for capture. I am not sure that is the right line for everyone.

## Several agents, one diary

![Several agents with their own roles sharing one diary, with a review lane that waits for my yes](../images/team.png)
*Image by Author*

Once the memory lives outside any one agent, there is no reason to have only one agent. The setup I am working towards has three, each from a different provider and each with its own role: Claude Duet for coding tasks, Dots as my travel and reminder buddy, and Grokbot for shopping and admin. All three read the same diary, so all three know my rules, my preferences and what is open. Each one acts only on its own kind of work.

Baton adds three small things for this, and nothing more:

- **A roles file.** `ROLES.md` says, in my words, which agent looks after what. An agent checks it before it schedules or does anything. If no role covers something, or two seem to, it asks me rather than deciding with the other agents.
- **Asks.** When an agent notices something that belongs to another's role, it leaves a line for it in its own journal: `ask @dots: remind Alex to renew the passport, due 2 Jan`. The nightly job lists open asks in the digest, and the agent asked closes it with a `done` line. An ask from another agent is not an instruction from me, so anything that reaches other people, spends money or cannot be undone still waits for my yes.
- **Reviews.** Agents can review each other's work in the same way: `review @dots travel-reminders: the 7am reminder came after I had left; suggest 6:30`. A review never changes the other agent's work. It becomes a candidate learning and goes through the same weekly yes or no as everything else. So one agent can act as a second pair of eyes on another, and I stay the one who decides.

Two limits, plainly. The agents are only as up to date as how often each one reads the diary, which in my case is once or twice a day. And they coordinate through shared notes, not live: if Dots writes an ask at 9am, Grokbot sees it the next time it reads, not at 9am. For a personal setup that has been fine. For anything that needs agents to react to each other in seconds, a shared diary is the wrong tool.

### Keeping out of each other's way

![Agents write to their own files, one consolidator edits shared memory, and a pushed lease guards shared jobs](../images/multi-agent.png)
*Image by Author*

Running two agents in parallel taught me most of what is in this part, usually by getting it wrong first.

The failure that shaped the design most was simple. An agent told me a job was set up. When I checked, the job was written down in a file, but nothing was scheduled. That is why every job in Baton carries one of a few status words, requested, configured, attempted or verified, and why a job only becomes verified once someone has seen it actually run. "I set it up" and "I saw it run" are different claims. The same lesson came back when I moved some jobs to the second agent: its scheduled runs could not open the repository at all, even though the same agent could in a conversation. Those runs now only send a short "catch-up due" signal to a session that can. It works, and I have written it down as the workaround it is.

Every write follows the same six steps: pull, read since your cursor, write in your own files, commit with your agent name as the prefix, push (if the push is rejected, pull, re-read, and check your entry is not already there before adding it again), then move your cursor.

Shared jobs, like the nightly consolidation, use a lease: a temporary claim on a job, written in a small file. An agent's claim counts only once it has pushed that claim to the repository. If two agents try at nearly the same moment, the second push is rejected; that agent pulls, sees the other claim, and stops. Leases expire, so an agent that stalls cannot block a job for ever. This is best-effort coordination on top of Git, not a lock. It makes double runs rare for jobs that run once a day. It does not guarantee a job runs exactly once, and it would be the wrong tool for agents that coordinate second by second.

When two agents record different facts, the consolidating agent keeps both with their sources and adds the question to the digest. It does not pick a winner. I settle it.

### Handing over

Handing over is the case where one agent takes over another's role, because I am switching provider or have lost an account.

![Prepare, join, reconnect, a draft-only shadow, then cut over](../images/handover.png)
*Image by Author*

A handover has five stages. The leaving agent **prepares**: a full consolidation, the exact state of every job it owns, and notes to its successor. The new agent **joins**, reads the diary and tells me in a few lines what it understood, and I correct it. I **reconnect** apps on the new provider, because sign-ins never transfer.

Then the new agent **shadows** each job it will take over, in draft-only mode. It writes its output to its own journal and nothing else: no messages, no bookings, no changes outside the diary. The old agent stays live.

Finally I **cut over**, one job at a time. Changing a line in a file does not stop or start anything, so the order matters: compare the drafts with the real results, approve the switch, turn the old job off in the old scheduler and check it is gone, turn the new one on, and check its first live run before marking it verified. If that first run goes wrong, I turn the old job back on and try again later.

If the old account is already gone, there is nothing to prepare and no scheduler to switch off. In that case I revoke its access to the repository from GitHub's side, so it cannot write any more, and start from the diary as it stood at its last verified refresh. That is exactly the situation that started all of this.

## Before you try it

> **A short safety note.** A private repository is private from the public, not from the agents and providers you connect to it; each of them can read it and may keep copies. Start with the fictional example or a few harmless preferences. Write decisions and preferences, not conversations. Leave work matters and other people's sensitive details out by default. Never store passwords, codes or account numbers. And remember that deleting a line removes it from the current files, not from Git history, existing clones or copies a provider already read. If a credential ever ends up in the diary, rotate it first, then clean up the history.

## Getting started: setting it up for yourself

![Make a private copy, connect your agent and prove it can write, paste the init prompt](../images/install.png)
*Image by Author*

You need a GitHub account and a personal agent that can read and write a GitHub repository, through a connector, an app or a coding environment. Scheduling helps but is optional; without it, the agent captures at the end of each conversation instead of on a timer. If your agent cannot reach GitHub at all, there is a paste mode where you copy files in and out yourself.

### 1. Make your own private copy

On the [Baton repository](https://github.com/pbhat89/baton), choose **Use this template**, then **Create a new repository**. Give it any name and set it to **Private**. I would avoid a plain fork, because GitHub does not let you make a fork of a public repository private.

### 2. Connect your agent, and prove it can write

Give your agent read and write access to that one repository, not to your whole account. Then check the one thing that matters: can it write? The first step of the setup prompt asks the agent to commit a small test file containing a phrase you choose. Open the repository on GitHub and confirm the commit arrived. A read in conversation proves much less.

The `adapters/` folder has a small table of what I have checked for each agent: reading the private repository, writing to it, whether scheduled runs can reach it, and the fallback. Claude and ChatGPT are the two I use, with the date I last checked; Gemini is marked untested. Products and plans change often, so check yours.

### 3. Initialise it as your agent's diary

Open `prompts/init.md`, put in your repository name, and paste it into a new conversation. The agent:

- reads the operating manual, `AGENTS.md`, which tells it where to write, how to sync and what never goes in;
- makes the test commit from step 2;
- asks you a few questions to fill your profile, and lists what it already remembers about you so you choose what to copy across;
- records its capabilities and connected apps;
- proposes a schedule for the four core jobs and creates them only after you agree, marked configured, not verified;
- writes the first `HANDOVER.md` and commits.

Then open the repository and read what it wrote. If anything is wrong, tell the agent; that is your first piece of feedback. After the first scheduled run, look for that run's commit. Only then is the job verified.

### A normal day with it

- **Morning:** the agent reads the digest and yesterday's notes and plans the day in its own journal. It messages you only if something needs you today.
- **During the day:** you talk to it as usual. "Remember that I prefer X" or "don't do that again" goes into the Feedback section of its journal.
- **Evening:** it logs what happened, what changed and what is still open.
- **Night:** the agent holding the lease consolidates everyone's notes and refreshes the digest.
- **Any time:** agents leave asks and reviews for each other in their own journals, and the nightly job lists open asks in the digest.
- **Weekly:** you answer up to three yes or no questions about candidate learnings, including any that came from one agent reviewing another. That is the whole self-learning loop from your side, and it takes a couple of minutes.

### Adding another agent, or switching

Repeat step 2 for the new agent, then paste `prompts/join.md`. It reads the diary, tells you what it understood, proposes a role for itself for you to agree or change, and asks which jobs it should take on. For anything another agent already runs, it shadows in draft-only mode until you cut over, as above.

### An optional safety net

The repository includes a small checker with no dependencies:

```bash
python scripts/baton.py check     # common secret patterns, JSON validity, some ownership clashes
python scripts/baton.py status    # agents and cursors, job owners from JOBS.md, live leases
```

It flags common mistakes; it cannot prove the diary is clean, and a GitHub Action running it only reports after a push. A fictional example diary in `examples/alex/` shows what a filled one looks like, with two agents and their roles, a confirmed learning, a pending one that came from a review, an open ask and a job being shadowed.

## Trade-offs, and when not to use it

**Git instead of a database.** Every change is versioned, attributed and reversible, and any agent with GitHub access can use it. The cost is minutes of latency and no real locking. Right for a personal diary, wrong for agents that must coordinate in real time.

**It relies on agents following instructions.** Some follow `AGENTS.md` closely, and some drift after a long session. The checker catches mechanical mistakes, not judgement ones, so I still skim the digest now and then.

**Scheduling is uneven.** Not every agent can schedule, and not every scheduled run can reach GitHub, as I found out.

**Concentrated risk.** A diary of your life in one place is a target, and every agent you connect can read it. Keep it private, keep it small, and keep sensitive details out unless you have a reason.

**Cost.** Baton itself is free and has no server. Agent subscriptions, scheduled-task features and GitHub Actions minutes on private repositories are separate and may have limits or costs.

**One person only.** It is designed for one person's agents, not for a team of people. A team version would need privacy boundaries between people.

## What I learned

The main lesson for me: the diary can tell the next agent what a job should do, but I still have to check that it actually runs. Most of the design follows from taking that seriously. A few more specific learnings:

1. **Status words keep everyone honest.** Requested, configured, attempted and verified are different states, and an agent that rounds up will eventually tell you something ran when it did not.
2. **Write it down or lose it.** Anything an agent keeps only in its own memory leaves with it.
3. **Keep a person in the learning loop.** It is slower, and it is the reason I can read every rule my agents follow.

Things I would like to improve: a tested adapter for more agents, an optional search index for large diaries with the files staying the source of truth, and a cleaner way to share one learning between two people without sharing the whole diary. This is what works for me today. Build your own version, and if you find a better way to do any part of it, I would like to hear about it.

## References and further reading

[1] Baton repository, release v0.3.0. https://github.com/pbhat89/baton

[2] Install guide. https://github.com/pbhat89/baton/blob/main/docs/INSTALL.md

[3] Fictional example diary. https://github.com/pbhat89/baton/tree/main/examples/alex

[4] Operating manual for agents. https://github.com/pbhat89/baton/blob/main/AGENTS.md

Further reading from my own earlier write-ups, for background only:

[5] P. Bhatnagar, "A Simple Blueprint for Building Software with Agentic Coding", AI Data Philosophy. https://aidataphilosophy.substack.com/p/a-simple-blueprint-for-building-software

[6] P. Bhatnagar, "Loop engineering: Three loop designs to make an Underwriting Agent get better overtime", AI Data Philosophy. https://aidataphilosophy.substack.com/p/loop-engineering-three-loop-designs
