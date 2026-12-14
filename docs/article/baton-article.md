<!--
Title: Baton: A Shared Diary for My Personal AI Agents
Subtitle: How several AI agents from different providers can work from one private GitHub repository, learn from feedback, and cover for each other
Tags: AI Agents, Personal AI, Agent Memory, Open Source, GitHub, Agentic AI
Images (all Image by Author, generated with matplotlib; source in the repo at docs/images/src/make_diagrams.py):
  - assets/cover.png, hero
  - assets/architecture.png, the parts of the diary, one line each
  - assets/team.png, four agents (Claude Duet, Dots, Grokbot, Muse) with roles, asks and a review lane
  - assets/covering.png, a backup agent covering a missed morning run
  - assets/data-model.png, what the diary stores and how it grows
  More diagrams (learning loop, handover, sync, install) live in the repo's docs.
Repo link: https://github.com/pbhat89/baton (release v0.4.0)
-->

# Baton: A Shared Diary for My Personal AI Agents

*How several AI agents from different providers can work from one private GitHub repository, learn from my feedback, and cover for each other.*

<p class="by">Prateek Bhatnagar · December 2026</p>

![Baton cover: three agents around one notebook](../images/cover.png)
*Image by Author*

For the last couple of months I have been running a personal cloud agent from one of the popular hyperscalers. It prepares my morning briefing, builds apps and code, keeps an eye on things I asked it to watch, and manages my calendar and mails. After bringing it up to be useful, productive and personalized, I lost the full history, context and utility of the assistant to an account change and a technical hiccup. Every big and small thing, from preferences to corrections, that I had given it over weeks was simply gone, and I had to start all over with the next one. That was the itch. The same thing happens if you simply switch between the hyperscalers. And moving memory from one assistant to another is still limited. There is no common format, what comes out is a flat list of facts, and the why behind them, the work in progress and the history of the jobs it ran stay behind. From then on I asked my agent to keep a private GitHub repository as its handover file: what it knows about me, what it runs, what is still open, updated every night.

A few weeks later I added a second agent from a different provider, and both now read and write that repository. Two things became clear. The repository was the part I valued most, more than either agent. And it was no longer a handover file: it was a shared diary that every agent works from, each with its own job. So I removed everything personal, fixed the parts that had caused me trouble, and published it as an open template called **Baton**.

The difference is ownership. The agents' native memory belongs to each provider. This memory is mine: I manage it myself, from learnings to events to logs, and it stays accessible to me whichever agent is up, down or gone.

I built this for my own use and have run it with two agents. Baton is a pattern, a blueprint you can copy and adapt, not a product, and what follows is my personal take basis that experience.

## What does the diary look like?

Plain text that any agent can read, and that I can read on my phone. A few lines, simplified from my own setup:

```markdown
## Rules that always apply
- "Only message me when something needs me." [stated]
- "No bookings, holds or payments without asking me first." [stated]

## Feedback
- [dots] morning-brief: "The audio had gaps. If it is late, send the written brief on time."

## Learnings
| L4 | If the audio isn't ready by 06:50, send the written brief first | feedback | confirmed |
```

Every line says where it came from: `[stated]` by me, `[inferred]` by an agent, or `[verified]` at its source. That small habit does a lot of the work.

What moves between agents is what they write down: preferences, rules, learnings, open loops and the definitions of the jobs they run. What does not move: sign-ins, the schedules running inside each provider, and anything an agent kept only in its own memory. The diary tells a new agent exactly what to recreate. It does not recreate it.

## How does it work?

![The parts of the diary, from capture to the one-page digest](../images/architecture.png)
*Image by Author*

Each part does one thing:

- **The journal is the scratchpad.** Each agent writes its own file per day: plans, what happened, my feedback.
- **The activity log is the record of what ran:** assigned, succeeded, failed, or covered by another agent.
- **Consolidation is the heart of it.** Once a night, one agent reads everything new and makes small edits to long-term memory.
- **Long-term memory is the memory:** my profile and rules in my words, projects and people, jobs and who owns them.
- **Feedback and learnings are where it gets better.** Once a week an agent turns repeated feedback into a candidate learning, with its source, and asks me yes or no. A yes confirms it, a no retires it, and silence lets it expire. Nothing changes inside any model; it is an agent following a prompt and writing to files.
- **The digest is the first page.** `HANDOVER.md` tells any agent what it needs to know, on one screen, and says when it was last refreshed.

One honest caveat on the learning gate. Agents read email and web pages, and any of those can contain text that looks like an instruction. Baton tells every agent that nothing it reads can become a rule by itself, but that is an instruction the agent follows, not a lock the repository enforces. So anything consequential, like paying or sending in my name, stays behind each agent product's own approval settings.

## Several agents, one diary

![Four agents, Claude Duet, Dots, Grokbot and Muse, each with its own role, sharing one diary, with a review lane that waits for my yes](../images/team.png)
*Image by Author*

Once the memory lives outside any one agent, there is no reason to have only one. The setup I am working towards has four, each from a different provider, for example Claude Duet for coding tasks, Dots as my travel and reminder buddy, Grokbot for shopping and admin, and Muse, which joins on trial and shadows one job in draft-only mode before it gets any of its own. All four read the same diary, so all four know my rules and what is open. Each acts only on its own kind of work, as set out in a short roles file.

They help each other through notes in the diary. One leaves an **ask** for another: `ask @dots: before Friday's fare check, remind Alex to check the loyalty points have credited`. One can **review** another's work, and that review reaches me as a candidate learning I say yes or no to. An ask from an agent is never treated as an instruction from me.

### Covering for each other

![Dots owns the morning brief; Claude Duet is its backup, finds the run missing at 07:20 and covers it](../images/covering.png)
*Image by Author*

A team also covers for each other. Say Dots owns my morning brief and, for whatever technical reason, its run fails one morning. The job can name a backup, Claude Duet, and a time to check, 07:20. At 07:20 Claude Duet looks in the activity log for today's brief. If Dots logged it, nothing happens. If not, Claude Duet claims that one run, sends the brief exactly as the job defines it, logs it as covered on Dots' behalf, and leaves Dots an ask to check its schedule.

Only jobs I gave a backup are covered, and the backup does only what the job already does, to the same people. It is best-effort: if both agents are down, the run is missed, and the next digest says so. And it works only if the backup is set up ahead of time, with the same connections and the ability to run on a schedule. An agent cannot take over a job it was never able to run.

### Handing over to a new agent

Replacing one agent with another works the same way, and it is where the name Baton comes from. The new agent reads the diary, then runs each job it will take over in draft-only mode next to the old agent: it writes what it would have sent, and sends nothing. Once its drafts match for a few runs and I agree, it takes over and the old agent steps back. The steps are in the [handover guide](https://github.com/pbhat89/baton/blob/main/docs/HANDOVER.md).

### What gets logged, and how it grows

![The files in the diary, grouped by how fast they grow, with the activity log at the centre](../images/data-model.png)
*Image by Author*

There is no database. Most of the diary is small and changes slowly; the activity log and journals grow every day. With three agents that is roughly 5,500 log lines a year, about a megabyte, which Git handles for years. To keep it manageable, agents read only the last 30 days, a short summary rolls up each month's runs and failures, and after a year old files move to an archive folder.

### What went wrong, and what it cannot do

Two things broke while I set this up, and both changed the design.

**A job that was set up but never ran.** An agent told me a job was scheduled. When I checked, the job was written in the diary, but nothing was scheduled with the provider. So every job in Baton now carries a status: requested, configured, attempted or verified. It becomes verified only once a run shows up in the activity log. "I set it up" and "I saw it run" are different claims.

**Scheduled runs that could not reach the diary.** When I moved some jobs to my second agent, its scheduled runs could not open the repository, even though the same agent could when I was chatting with it. So those runs now post a short "catch-up due" note, and a chat session picks it up and does the reading and writing. It is a workaround, and the diary records it as one.

**It is not live.** Each agent is only as up to date as its last read of the diary. Mine read it once or twice a day, and you can set your own cadence. That is fine for personal errands; agents that must react to each other within seconds need a different tool.

## Give it a try

Three steps, with the details in the [install guide](https://github.com/pbhat89/baton/blob/main/docs/INSTALL.md):

1. **Make a private copy.** On the [Baton repository](https://github.com/pbhat89/baton), choose **Use this template** and set your copy to **Private**.
2. **Connect one agent** to that repository and prove it can write: the setup prompt makes a test commit you can see on GitHub.
3. **Paste the init prompt** (`prompts/init.md`). The agent asks you a few questions, proposes its daily routines, and writes the first digest. After its first scheduled run, check the commit before you trust it.

> **Before you start:** a private repository is private from the public, not from the agents you connect. Write preferences and decisions, not conversations, and never passwords or account numbers. Deleting a line does not remove it from Git history.

## Trade-offs

**Git instead of a database.** Every change is versioned and reversible, and any agent with GitHub access can use it. The cost is minutes of latency and no real locking.

**It relies on agents following instructions.** Some drift after a long session. A small checker in the repo catches mechanical mistakes, not judgement ones, so I still skim the digest now and then.

**Cost.** Baton itself is free and has no server. Agent subscriptions and scheduled-task features will of course cost money. 

## What I learned

The diary can tell the next agent what a job should do, but I still have to check that it actually runs. Most of the design follows from that. Own the memory rather than renting it from one provider, write it down or lose it, keep a person in the learning loop, and treat "I set it up" and "I saw it run" as different claims.

This is what works for me today. Build your own version, and if you find a better way to do any part of it, I would like to hear about it.

## References

[1] Baton repository, release v0.4.0. https://github.com/pbhat89/baton

[2] Install guide. https://github.com/pbhat89/baton/blob/main/docs/INSTALL.md

[3] How several agents share the diary, cover for each other and hand over. https://github.com/pbhat89/baton/blob/main/docs/MULTI_AGENT.md

[4] P. Bhatnagar, "Loop engineering: Three loop designs to make an Underwriting Agent get better overtime", AI Data Philosophy. https://aidataphilosophy.substack.com/p/loop-engineering-three-loop-designs
