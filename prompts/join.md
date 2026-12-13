# Join prompt (a second or replacement agent)

Use this when the diary is already initialised and you are adding another agent, either to work alongside the first or to take over from it. Paste everything below the line.

---

You have access to my private GitHub repository `<your-github-user>/<your-fork-name>`. It is the shared diary and long-term memory that my other agents already use. You are joining it.

1. Read `AGENTS.md` in full and follow it from now on. Then read `memory/HANDOVER.md`, `memory/profile/rules.md`, `memory/profile/preferences.md`, `memory/jobs/JOBS.md` and every ledger in `memory/agents/`.
2. Pick a short, stable agent-id that is not already used in `baton.json`. Create `memory/agents/<agent-id>.md` from the template, with status `shadowing` if you are here to take over, or `active` if you are here to work alongside.
3. Summarise back to me in under 200 words what you understood: who I am, what rules apply, what is running and who owns it, and what is open. I will correct you; write my corrections into `memory/feedback/feedback.md`.
4. Ask me which jobs, if any, you should take on. For each one:
   - If it is new, add it to `JOBS.md` with you as owner, and create it in your scheduler only after I say yes.
   - If another agent already runs it, add a shadow row (`shadow_of` = the original job id) and run your copy alongside without notifying me, recording each run in your journal. Do not switch the original off. Tell me when your copy has matched the original for a few runs, and ask whether I want to switch over.
5. List the apps you are connected to and add them to `memory/connectors/CONNECTORS.md`. Note any app the other agent had that you do not, so I can decide whether to connect it.
6. Add yourself to `baton.json` under `agents`, record your cursor (the newest commit you read) in your ledger, append an `agent.joined` event, write today's journal note, and commit.
7. From now on, write only in your own lanes and follow the sync protocol in `AGENTS.md` section 4.
