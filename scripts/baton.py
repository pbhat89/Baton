#!/usr/bin/env python3
"""
baton.py: small helpers for a Baton diary. Python 3.9+, standard library only.

Commands
  check                      flag common secret patterns, validate JSON files, flag some ownership clashes
  status                     show registered agents and cursors, roles, job owners from JOBS.md, live leases
  new-day --agent ID         create today's journal file for an agent (owner's time zone)
  lease claim JOB --agent ID [--hours N]
  lease release JOB --agent ID

Run from the repository root, or pass --root PATH.
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from datetime import datetime, timedelta, timezone
from pathlib import Path

try:  # zoneinfo is standard from 3.9, but tz data may be missing on some systems
    from zoneinfo import ZoneInfo
except ImportError:  # pragma: no cover
    ZoneInfo = None  # type: ignore

# ---------------------------------------------------------------------------
# Secret patterns. Deliberately conservative: a false positive costs a glance,
# a false negative can cost an account. Extend in a pull request.
# ---------------------------------------------------------------------------
SECRET_PATTERNS = [
    ("GitHub token", re.compile(r"\b(ghp|gho|ghu|ghs|ghr)_[A-Za-z0-9]{30,}\b")),
    ("GitHub fine-grained token", re.compile(r"\bgithub_pat_[A-Za-z0-9_]{40,}\b")),
    ("OpenAI-style key", re.compile(r"\bsk-[A-Za-z0-9_\-]{20,}\b")),
    ("AWS access key", re.compile(r"\bAKIA[0-9A-Z]{16}\b")),
    ("Google API key", re.compile(r"\bAIza[0-9A-Za-z_\-]{35}\b")),
    ("Slack token", re.compile(r"\bxox[abposr]-[A-Za-z0-9\-]{10,}\b")),
    ("Private key block", re.compile(r"-----BEGIN [A-Z ]*PRIVATE KEY-----")),
    ("JWT", re.compile(r"\beyJ[A-Za-z0-9_\-]{10,}\.[A-Za-z0-9_\-]{10,}\.[A-Za-z0-9_\-]{10,}\b")),
    ("Password assignment", re.compile(r"(?i)\b(password|passwd|pwd|pin|passcode)\s*[:=]\s*\S{4,}")),
    ("Possible card number", re.compile(r"\b(?:\d[ -]?){13,19}\b")),
]

TEXT_SUFFIXES = {".md", ".json", ".jsonl", ".txt", ".yml", ".yaml", ".py"}
SKIP_DIRS = {".git", "__pycache__", "node_modules", "tests"}


def luhn_ok(digits: str) -> bool:
    """Return True if a digit string passes the Luhn checksum used by payment cards."""
    total, parity = 0, len(digits) % 2
    for i, ch in enumerate(digits):
        d = int(ch)
        if i % 2 == parity:
            d *= 2
            if d > 9:
                d -= 9
        total += d
    return total % 10 == 0


def iter_text_files(root: Path):
    for path in root.rglob("*"):
        if any(part in SKIP_DIRS for part in path.parts):
            continue
        if path.is_file() and path.suffix in TEXT_SUFFIXES:
            yield path


def load_json(path: Path, problems: list[str]):
    try:
        return json.loads(path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        problems.append(f"missing: {path}")
    except json.JSONDecodeError as exc:
        problems.append(f"invalid JSON in {path}: {exc}")
    return None


def owner_tz(root: Path):
    manifest = json.loads((root / "baton.json").read_text(encoding="utf-8"))
    tz_name = (manifest.get("owner") or {}).get("timezone") or ""
    if tz_name and ZoneInfo is not None:
        try:
            return ZoneInfo(tz_name)
        except Exception:
            pass
    return timezone.utc


# ---------------------------------------------------------------------------
# check
# ---------------------------------------------------------------------------
def cmd_check(root: Path) -> int:
    problems: list[str] = []
    warnings: list[str] = []

    # 1. secrets
    for path in iter_text_files(root):
        if path.name == "baton.py":  # this file contains the patterns themselves
            continue
        try:
            text = path.read_text(encoding="utf-8")
        except UnicodeDecodeError:
            continue
        for lineno, line in enumerate(text.splitlines(), 1):
            for label, pattern in SECRET_PATTERNS:
                for match in pattern.finditer(line):
                    if label == "Possible card number":
                        digits = re.sub(r"\D", "", match.group(0))
                        if not (13 <= len(digits) <= 19 and luhn_ok(digits)):
                            continue
                    problems.append(f"{path.relative_to(root)}:{lineno}: looks like a {label}")

    # 2. JSON files
    manifest = load_json(root / "baton.json", problems)
    leases = load_json(root / "memory" / "jobs" / "leases.json", problems)
    event_files = sorted((root / "memory" / "events").rglob("*.jsonl"))
    for path in event_files:
        for lineno, line in enumerate(path.read_text(encoding="utf-8").splitlines(), 1):
            if not line.strip():
                continue
            try:
                event = json.loads(line)
                for key in ("ts", "agent", "type"):
                    if key not in event:
                        problems.append(f"{path.relative_to(root)}:{lineno}: event missing '{key}'")
            except json.JSONDecodeError:
                problems.append(f"{path.relative_to(root)}:{lineno}: not valid JSON")

    # 3. manifest sanity
    agent_ids: set[str] = set()
    if manifest:
        for agent in manifest.get("agents", []):
            aid = agent.get("id", "")
            if not re.fullmatch(r"[a-z][a-z0-9-]{1,30}", aid):
                problems.append(f"baton.json: agent id '{aid}' should be short, lowercase, letters/digits/hyphens")
            if aid in agent_ids:
                problems.append(f"baton.json: agent id '{aid}' is registered twice")
            agent_ids.add(aid)
            if not (root / "memory" / "agents" / f"{aid}.md").exists():
                warnings.append(f"agent '{aid}' has no ledger at memory/agents/{aid}.md")
        if manifest.get("initialised") and not manifest.get("owner", {}).get("visibility_confirmed_private"):
            warnings.append("baton.json: repository privacy has not been confirmed")

    # 3b. event lanes: memory/events/YYYY-MM/<agent>.jsonl
    eroot = root / "memory" / "events"
    for path in event_files:
        rel = path.relative_to(eroot)
        if len(rel.parts) != 2 or not re.fullmatch(r"\d{4}-\d{2}", rel.parts[0]):
            warnings.append(f"event file outside a monthly folder (expected events/YYYY-MM/<agent>.jsonl): memory/events/{rel}")
        elif agent_ids and path.stem not in agent_ids:
            warnings.append(f"events written by unregistered agent '{path.stem}': memory/events/{rel}")

    # 4. journal lanes: memory/journal/YYYY-MM-DD/<agent>.md
    jroot = root / "memory" / "journal"
    for path in jroot.rglob("*.md"):
        rel = path.relative_to(jroot)
        if rel.name == "README.md" or rel.parts[0] == "archive":
            continue
        if len(rel.parts) != 2 or not re.fullmatch(r"\d{4}-\d{2}-\d{2}", rel.parts[0]):
            warnings.append(f"journal file outside a dated folder: memory/journal/{rel}")
        elif agent_ids and path.stem not in agent_ids:
            warnings.append(f"journal written by unregistered agent '{path.stem}': memory/journal/{rel}")

    # 4b. roles: every agent named in ROLES.md is registered
    for role in read_roles(root):
        if agent_ids and role["agent"] not in agent_ids:
            warnings.append(f"ROLES.md names unregistered agent '{role['agent']}'")

    # 5. one owner per job, and no two live leases on one job
    jobs_md = root / "memory" / "jobs" / "JOBS.md"
    if jobs_md.exists():
        owners: dict[str, set[str]] = {}
        for line in jobs_md.read_text(encoding="utf-8").splitlines():
            cells = [c.strip() for c in line.strip().strip("|").split("|")]
            if len(cells) < 8 or cells[0] in ("id", "") or set(cells[0]) <= {"-"}:
                continue
            job_id, owner, status, shadow_of = cells[0], cells[2], cells[4].lower(), cells[7]
            if shadow_of or status in ("ended", "superseded"):
                continue
            if owner:
                owners.setdefault(job_id, set()).add(owner)
        for job_id, who in owners.items():
            if len(who) > 1:
                problems.append(f"JOBS.md: job '{job_id}' has more than one owner: {', '.join(sorted(who))}")
    if leases:
        now = datetime.now(timezone.utc)
        live: dict[str, list[str]] = {}
        for lease in leases.get("leases", []):
            try:
                until = datetime.fromisoformat(lease["until"])
            except (KeyError, ValueError):
                problems.append(f"leases.json: malformed lease {lease}")
                continue
            if until.tzinfo is None:
                until = until.replace(tzinfo=timezone.utc)
            if until > now:
                live.setdefault(lease.get("job", "?"), []).append(lease.get("agent", "?"))
        for job, who in live.items():
            if len(who) > 1:
                problems.append(f"leases.json: job '{job}' has {len(who)} live leases ({', '.join(who)})")

    for w in warnings:
        print(f"warning: {w}")
    for p in problems:
        print(f"problem: {p}")
    if problems:
        print(f"\n{len(problems)} problem(s) found. Fix them before pushing.")
        return 1
    print(f"check passed ({len(warnings)} warning(s)).")
    return 0


# ---------------------------------------------------------------------------
# status
# ---------------------------------------------------------------------------
def read_jobs(root: Path):
    """Return rows of memory/jobs/JOBS.md as dicts (id, owner, cadence, status, shadow_of)."""
    jobs_md = root / "memory" / "jobs" / "JOBS.md"
    rows = []
    if not jobs_md.exists():
        return rows
    for line in jobs_md.read_text(encoding="utf-8").splitlines():
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 8 or cells[0] in ("id", "") or set(cells[0]) <= {"-"}:
            continue
        rows.append({"id": cells[0], "owner": cells[2], "cadence": cells[3],
                     "status": cells[4], "shadow_of": cells[7]})
    return rows


def read_roles(root: Path):
    """Return rows of memory/agents/ROLES.md as dicts (agent, looks_after, reviews)."""
    roles_md = root / "memory" / "agents" / "ROLES.md"
    rows = []
    if not roles_md.exists():
        return rows
    for line in roles_md.read_text(encoding="utf-8").splitlines():
        if not line.strip().startswith("|"):
            continue
        cells = [c.strip() for c in line.strip().strip("|").split("|")]
        if len(cells) < 3 or cells[0] in ("Agent", "") or set(cells[0]) <= {"-"}:
            continue
        rows.append({"agent": cells[0], "looks_after": cells[1], "reviews": cells[2]})
    return rows


def cmd_status(root: Path) -> int:
    manifest = json.loads((root / "baton.json").read_text(encoding="utf-8"))
    print(f"owner: {manifest.get('owner', {}).get('alias') or '(not set)'}  "
          f"tz: {manifest.get('owner', {}).get('timezone') or '(not set)'}  "
          f"initialised: {manifest.get('initialised')}")
    print(f"consolidation owner: {manifest.get('consolidation', {}).get('owner_agent') or '(not set)'}")
    print("\nagents:")
    for agent in manifest.get("agents", []) or [{"id": "(none registered)"}]:
        ledger = root / "memory" / "agents" / f"{agent.get('id')}.md"
        cursor = "-"
        if ledger.exists():
            rows = [l for l in ledger.read_text(encoding="utf-8").splitlines()
                    if re.match(r"\|\s*\d{4}-\d{2}-\d{2}", l)]
            if rows:
                cursor = rows[-1].split("|")[2].strip()
        print(f"  {agent.get('id'):<12} status={agent.get('status', '-'):<10} cursor={cursor}")
    roles = read_roles(root)
    if roles:
        print("\nroles (from memory/agents/ROLES.md):")
        for role in roles:
            extra = f"  reviews: {role['reviews']}" if role["reviews"] else ""
            print(f"  {role['agent']:<12} {role['looks_after']}{extra}")
    print("\njobs (from memory/jobs/JOBS.md; check the real scheduler before trusting a status):")
    jobs = read_jobs(root)
    for job in jobs:
        shadow = f"  shadow of {job['shadow_of']}" if job["shadow_of"] else ""
        print(f"  {job['id']:<26} owner={job['owner'] or '-':<10} {job['status'] or '-':<11} {job['cadence']}{shadow}")
    if not jobs:
        print("  (none)")
    leases = json.loads((root / "memory" / "jobs" / "leases.json").read_text(encoding="utf-8"))
    now = datetime.now(timezone.utc)
    live, expired = [], 0
    for lease in leases.get("leases", []):
        try:
            until = datetime.fromisoformat(lease["until"])
        except (KeyError, ValueError):
            continue
        if until.tzinfo is None:
            until = until.replace(tzinfo=timezone.utc)
        if until > now:
            live.append(lease)
        else:
            expired += 1
    print("\nlive leases (as of the last pull):")
    for lease in live:
        print(f"  {lease['job']:<26} {lease['agent']:<10} until {lease['until']}")
    if not live:
        print("  (none)")
    if expired:
        print(f"  ({expired} expired lease record(s) ignored)")
    return 0


# ---------------------------------------------------------------------------
# new-day
# ---------------------------------------------------------------------------
def cmd_new_day(root: Path, agent: str) -> int:
    today = datetime.now(owner_tz(root)).date().isoformat()
    path = root / "memory" / "journal" / today / f"{agent}.md"
    if path.exists():
        print(f"exists: {path.relative_to(root)}")
        return 0
    path.parent.mkdir(parents=True, exist_ok=True)
    path.write_text(f"# {today} · {agent}\n\n## Morning\n\n## Evening\n\n## Feedback\n\n## For other agents\n", encoding="utf-8")
    print(f"created: {path.relative_to(root)}")
    return 0


# ---------------------------------------------------------------------------
# lease
# ---------------------------------------------------------------------------
def cmd_lease(root: Path, action: str, job: str, agent: str, hours: float) -> int:
    path = root / "memory" / "jobs" / "leases.json"
    data = json.loads(path.read_text(encoding="utf-8"))
    now = datetime.now(owner_tz(root))
    keep = []
    for lease in data.get("leases", []):
        until = datetime.fromisoformat(lease["until"])
        if until.tzinfo is None:
            until = until.replace(tzinfo=timezone.utc)
        if until <= now:
            continue  # drop expired leases while we are here
        keep.append(lease)
    if action == "claim":
        holders = [l for l in keep if l["job"] == job and l["agent"] != agent]
        if holders:
            print(f"refused: '{job}' is leased to {holders[0]['agent']} until {holders[0]['until']}")
            return 2
        keep = [l for l in keep if not (l["job"] == job and l["agent"] == agent)]
        keep.append({
            "job": job,
            "agent": agent,
            "claimed": now.isoformat(timespec="seconds"),
            "until": (now + timedelta(hours=hours)).isoformat(timespec="seconds"),
        })
        print(f"claimed locally: {job} by {agent} for {hours}h.\n"
              "This only changed your local file. Commit and push it now; the claim counts only once the push succeeds.\n"
              "If the push is rejected, pull, run this again, and stop if another agent now holds the job.")
    else:
        before = len(keep)
        keep = [l for l in keep if not (l["job"] == job and l["agent"] == agent)]
        print("released." if len(keep) < before else "nothing to release.")
    data["leases"] = keep
    path.write_text(json.dumps(data, indent=2) + "\n", encoding="utf-8")
    return 0


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="Helpers for a Baton agent diary")
    parser.add_argument("--root", default=".", help="repository root (default: current folder)")
    sub = parser.add_subparsers(dest="cmd", required=True)
    sub.add_parser("check")
    sub.add_parser("status")
    nd = sub.add_parser("new-day")
    nd.add_argument("--agent", required=True)
    ls = sub.add_parser("lease")
    ls.add_argument("action", choices=["claim", "release"])
    ls.add_argument("job")
    ls.add_argument("--agent", required=True)
    ls.add_argument("--hours", type=float, default=2.0)
    args = parser.parse_args(argv)

    root = Path(args.root).resolve()
    if not (root / "baton.json").exists():
        print(f"no baton.json in {root}; run from the repository root or pass --root")
        return 2
    if args.cmd == "check":
        return cmd_check(root)
    if args.cmd == "status":
        return cmd_status(root)
    if args.cmd == "new-day":
        return cmd_new_day(root, args.agent)
    return cmd_lease(root, args.action, args.job, args.agent, args.hours)


if __name__ == "__main__":
    sys.exit(main())
