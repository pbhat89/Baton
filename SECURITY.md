# Security

## Reporting

If you find a way the protocol, prompts or checker could lead an agent to leak private data or accept instructions it should not, please report it privately through GitHub's "Report a vulnerability" on this repository rather than in a public issue.

## Scope

- Prompt designs that let content an agent reads (email, web pages, files) change rules or jobs.
- Gaps in `scripts/baton.py check` for common credential formats.
- Documentation that could lead someone to make a personal diary public.

## Out of scope

The security of the agent providers themselves, and of GitHub. Report those to the providers.
