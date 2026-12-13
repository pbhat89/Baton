# FAQ

**Does my agent need special support for Baton?**
No. It needs to read and write a GitHub repository, or let you paste files in and out. Everything else is prompts and plain files.

**What if my agent has its own memory already?**
Keep using it. Baton is the layer you own and can move. The init prompt asks the agent to list what it already knows so you can choose what to copy across.

**Why not a vector database or a memory API?**
Because you can read Markdown on your phone, fix a wrong fact with one edit, and any agent can use it without an SDK. A future version could add an index for search over a large diary; the files would stay the source of truth.

**How big does it get?**
Journals grow by a few kilobytes a day per agent. Long-term memory stays small because consolidation edits rather than appends. Archive old journal years if the folder gets large.

**Can two agents really work at the same time?**
Yes, within the limits of Git and of the agents following the rules. They write in their own files, shared files have one routine writer, and shared jobs use leases that count only once pushed. That makes collisions and double runs rare, not impossible. It is not designed for agents coordinating second by second.

**What about agents that cannot schedule?**
They run the evening capture at the end of each working session. If no agent in your setup can schedule, consolidation happens whenever you ask for it.

**Is this safe?**
It is a set of files and instructions, so it is as safe as the agents that follow them and the access you give them. Keep the repository private, never store credentials, give each agent access to this one repository only, and keep anything consequential (payments, sending in your name) behind your agent product's own approval settings rather than behind this diary. Read [PRIVACY.md](PRIVACY.md).

**Is "self-learning" model training?**
No. Nothing changes inside any model. A weekly prompt asks an agent to look for patterns in your feedback and propose candidate learnings in a file. You say yes or no, and agents read the confirmed ones next time.

**What does it cost?**
Baton itself is free and has no server. Your agent subscriptions, any scheduled-task features and GitHub Actions minutes on private repositories are separate and may have limits or costs. Delete `.github/workflows/check.yml` if you do not want Actions to run.

**Can I use it for a team?**
It is designed for one person. A team version would need per-person privacy boundaries, which this does not have. Ideas welcome in the issues.

## Is Baton only for handing over between agents?

No. It is a shared diary first. Several agents can work from it at the same time, each with its own role in `memory/agents/ROLES.md`, leaving asks and reviews for each other in their journals. Handover is the case where one agent takes over another's role. See [MULTI_AGENT.md](MULTI_AGENT.md).

## Do the agents talk to each other?

Only through the diary. An agent writes an ask or a review in its own journal; another agent sees it the next time it reads the diary, and the nightly consolidation lists open asks in `HANDOVER.md`. Nothing is live, and the agents are only as up to date as how often each one reads. An ask from one agent is never treated as an instruction from you.
