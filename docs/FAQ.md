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
Yes, within the limits of Git. They write in separate lanes, shared files have one routine writer, and shared jobs use leases. It is not designed for agents coordinating second by second.

**What about agents that cannot schedule?**
They run the evening capture at the end of each working session. If no agent in your setup can schedule, consolidation happens whenever you ask for it.

**Is this safe?**
Safer than leaving everything inside one provider, in my view, but only if your repository is private, you never store credentials, and you keep the owner-gated rule in place. Read [PRIVACY.md](PRIVACY.md).

**Can I use it for a team?**
It is designed for one person. A team version would need per-person privacy boundaries, which this does not have. Ideas welcome in the issues.
