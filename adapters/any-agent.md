# Any other agent, and paste mode

## Agents with repository access

Any agent that can read and write a Git repository can use Baton: give it access to your private diary only, prove it can write with a test commit you can see on GitHub, then paste `prompts/init.md` or `prompts/join.md`. Coding agents that run in a terminal can also use `scripts/baton.py`.

## Paste mode: agents without GitHub access

Some agents cannot touch GitHub at all. They can still join, with you as the courier.

**Reading in.** Paste `AGENTS.md` and `memory/HANDOVER.md` at the start of a conversation. Paste other files when the task needs them. On a phone, the GitHub app or a browser view of the raw file works.

**Writing out.** At the end of a session, paste this:

> Following AGENTS.md, write today's evening capture for agent-id `<id>` as a single Markdown block I can save as `memory/journal/<today>/<id>.md`. Put the owner's feedback under a `## Feedback` heading in that same block. Then list any events for `memory/events/<yyyy-mm>/<id>.jsonl` in a second block. Do not edit any other file.

Save the blocks yourself (the GitHub web editor is fine). The next nightly consolidation, run by an agent that does have access, folds them in.

Paste-mode agents never hold leases and never own shared jobs.
