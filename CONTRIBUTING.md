# Contributing

Baton is a blueprint more than a product, so the most valuable contributions are about design and real-world use.

## Good first contributions

- **An adapter note** for an agent you got working (or could not). Include the date you tested and what you could and could not do.
- **A failure story.** Something went wrong when two agents shared a diary, or a handover lost something. Open an issue with what happened; these shape the protocol.
- **Secret patterns** for `scripts/baton.py check` that you have seen leak in practice.
- **Prompt improvements** that made your agent follow `AGENTS.md` more reliably. Say which agent and what changed.

## Ground rules

- **Never include personal data** in an issue, pull request or example: not yours, not anyone else's. Use the fictional `examples/alex/` style.
- **Keep it plain.** Markdown, JSON and standard-library Python. A new dependency needs a strong reason.
- **Protocol changes need an issue first.** Changes to `AGENTS.md`, the folder layout or the status vocabulary affect every fork. Open an issue describing the problem before the pull request.
- **Be honest about what is tested.** If you have not run it end to end, say so.

## Pull requests

1. Fork, branch, change.
2. Run `python scripts/baton.py check` and `python -m unittest discover -s tests` from the repository root.
3. Update `CHANGELOG.md` under "Unreleased".
4. Describe the problem the change solves, then the change.

## Versioning

`baton.json` carries a `schema_version`. A change that would make an existing diary invalid bumps the minor version (0.1 to 0.2) and must include migration notes in `CHANGELOG.md`.

## Conduct

Be kind and assume good faith. See [CODE_OF_CONDUCT.md](CODE_OF_CONDUCT.md).
