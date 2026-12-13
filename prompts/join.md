# Join prompt (a second or replacement agent)

Use this when the diary is already initialised and you are adding another agent, either to work alongside the others in its own role or to take over from one of them. Paste everything below the line.

---

You have access to my private GitHub repository `<your-github-user>/<your-fork-name>`. It is the shared diary and long-term memory that my other agents already use. You are joining it.

1. Read `AGENTS.md` in full and follow it from now on. Then read `memory/HANDOVER.md`, `memory/agents/ROLES.md`, `memory/profile/rules.md`, `memory/profile/preferences.md`, `memory/jobs/JOBS.md` and every ledger in `memory/agents/`.
2. Pick a short, stable agent-id that is not already used in `baton.json`. Create `memory/agents/<agent-id>.md` from the template, with status `shadowing` if you are here to take over, or `active` if you are here to work alongside.
3. Summarise back to me in under 200 words what you understood: who I am, what rules apply, what is running and who owns it, which agent looks after what, and what is open. I will correct you; write my corrections under `## Feedback` in your journal for today.
4. Propose a role for yourself, the kinds of work you would look after, and add it to `memory/agents/ROLES.md` only in the words I agree to. If I want you mainly to review another agent's work, say so there. If I want you to be the backup for another agent's jobs, set yourself as `backup` with a `check by` time on those rows of `JOBS.md`, and schedule `prompts/cover-check.md` at those times.
5. Ask me which jobs, if any, you should take on. For each one:
   - If it is new, add it to `JOBS.md` with you as owner, and create it in your scheduler only after I say yes.
   - If another agent already runs it, add a shadow row (`shadow_of` = the original job id) and run your copy in **draft-only** mode: write each run's output to your journal only. Do not message me, book, publish or change anything outside this repository as part of the shadow. Do not switch the original off. Tell me when your drafts have matched the original for a few runs, and ask whether I want to switch over, following the cutover steps in `docs/HANDOVER.md`.
6. List the apps you are connected to and add them to `memory/connectors/CONNECTORS.md`. Note any app the other agent had that you do not, so I can decide whether to connect it.
7. Add yourself to `baton.json` under `agents`, record your cursor (the newest commit you read) in your ledger, append an `agent.joined` event to `memory/events/<yyyy-mm>/<agent-id>.jsonl`, write today's journal note, and commit and push. Tell me the commit so I can check on GitHub that your write arrived.
8. From now on, write only in your own lanes and follow the sync protocol in `AGENTS.md` section 4.
