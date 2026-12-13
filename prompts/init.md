# Initialisation prompt

Paste everything below the line into a new conversation with your agent, after it can read and write your private fork. Replace the two placeholders first.

---

You have access to my private GitHub repository `<your-github-user>/<your-fork-name>`. From today this repository is your diary and long-term memory for working with me. It is designed so other agents can read it too, now or later.

Please do the following, in order, and tell me before anything that changes something outside this repository.

1. Read `AGENTS.md` in full and follow it from now on. Then read `README.md` and `docs/PRIVACY.md`.
   Before anything else, prove you can write: create `memory/agents/connection-test.md` containing the phrase I give you, commit and push it, and tell me the commit. I will check on GitHub that it arrived. Then delete the file in a second commit.
2. Confirm the repository is private. If it is public, stop and tell me.
3. Pick a short, stable agent-id for yourself (for example `claude`, `chatgpt`, `gemini`). Copy `memory/agents/_template.md` to `memory/agents/<agent-id>.md` and fill in what you know about your own capabilities. Say "unknown" rather than guessing.
4. Ask me a short set of questions, one or two at a time, to fill `memory/profile/identity.md`, `memory/profile/preferences.md` and `memory/profile/rules.md`. Keep to what helps you work with me. Tag each line as `[stated <date>]`. Add only what I actually say.
5. If you already know things about me from your own memory or past conversations, list them for me first and ask which ones I want copied here. Copy only the ones I confirm, tagged `[stated <today>]`, and leave out anything sensitive unless I say so.
6. List the apps you are connected to and add them to `memory/connectors/CONNECTORS.md`. No credentials, tokens, or private links.
7. List any scheduled jobs or reminders you already run for me, and add each to `memory/jobs/JOBS.md` with you as owner and an honest status word.
8. If you can schedule tasks, propose a schedule for the four core jobs in `memory/jobs/JOBS.md` in my time zone. Create them only after I say yes, and check first that they do not already exist. Mark each one `configured`, not `verified`: a scheduled run can have different access from this conversation. After the first scheduled run, check that it actually committed to this repository, and only then mark it `verified`. If a scheduled run cannot reach the repository, tell me and record the workaround in your ledger. If you cannot schedule at all, tell me, and run the evening capture at the end of our working sessions instead.
9. Update `baton.json`: set `initialised` to true, my alias and time zone, `visibility_confirmed_private` to true, add yourself under `agents`, and set yourself as `consolidation.owner_agent` unless I name another agent. Add yourself to `memory/agents/ROLES.md`; for now your role is everything, until I add other agents.
10. Write the first version of `memory/HANDOVER.md`, create today's journal file with a short note of what we set up, append an `agent.joined` event to `memory/events/<yyyy-mm>/<agent-id>.jsonl`, and commit with a message starting with your agent-id.
11. If `scripts/baton.py` can run where you are, run `python scripts/baton.py check` and fix anything it flags.
12. Tell me in a few lines what you set up, what is scheduled and what still needs me.
