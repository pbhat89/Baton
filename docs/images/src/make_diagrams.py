"""
Draws the Baton diagrams in docs/images/. Needs matplotlib (a dev dependency only;
the diary itself has no dependencies).

    python docs/images/src/make_diagrams.py
"""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import FancyArrowPatch, FancyBboxPatch, Circle, Wedge  # noqa: E402

OUT = Path(__file__).resolve().parent.parent
plt.rcParams["font.family"] = ["Inter", "DejaVu Sans"]

INK = "#13233a"
MUTED = "#5b6b82"
LINE = "#8796ab"
C = {
    "capture": ("#eaf2fb", "#4a7fc1"),
    "journal": ("#fff4e0", "#d08a1e"),
    "consol": ("#f3ecfb", "#7a55b5"),
    "memory": ("#e8f6ef", "#2f8f63"),
    "digest": ("#fdeaea", "#c0504d"),
    "agent": ("#eef1f5", "#4b5b72"),
    "owner": ("#fff9d6", "#a88a00"),
}


def canvas(w=16, h=9, xmax=160, ymax=90):
    fig, ax = plt.subplots(figsize=(w, h), dpi=150)
    ax.set_xlim(0, xmax)
    ax.set_ylim(0, ymax)
    ax.axis("off")
    fig.patch.set_facecolor("white")
    return fig, ax


def box(ax, x, y, w, h, text, kind="agent", size=12, weight="normal", sub=None, r=1.6, lw=1.6):
    fc, ec = C[kind]
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle=f"round,pad=0,rounding_size={r}",
                                fc=fc, ec=ec, lw=lw))
    if sub:
        ax.text(x + w / 2, y + h / 2 + h * 0.13, text, ha="center", va="center",
                fontsize=size, color=INK, weight=weight, wrap=True)
        ax.text(x + w / 2, y + h / 2 - h * 0.2, sub, ha="center", va="center",
                fontsize=size - 3, color=MUTED, linespacing=1.3)
    else:
        ax.text(x + w / 2, y + h / 2, text, ha="center", va="center",
                fontsize=size, color=INK, weight=weight, linespacing=1.3)


def arrow(ax, p, q, color=LINE, rad=0.0, lw=1.8, style="-|>", ls="-", conn=None, z=2):
    ax.add_patch(FancyArrowPatch(p, q, arrowstyle=style, mutation_scale=16, color=color,
                                 lw=lw, connectionstyle=conn or f"arc3,rad={rad}", linestyle=ls,
                                 shrinkA=2, shrinkB=2, zorder=z))


def label(ax, x, y, text, size=10, color=MUTED, **kw):
    ax.text(x, y, text, fontsize=size, color=color, ha=kw.pop("ha", "center"),
            va=kw.pop("va", "center"), **kw)


def title(ax, text, sub=None, ymax=90, xmax=160):
    ax.text(3, ymax - 4, text, fontsize=20, weight="bold", color=INK, ha="left", va="center")
    if sub:
        ax.text(3, ymax - 9, sub, fontsize=12, color=MUTED, ha="left", va="center")


def save(fig, name):
    fig.savefig(OUT / name, bbox_inches="tight", pad_inches=0.25, facecolor="white")
    plt.close(fig)
    print("wrote", OUT / name)


# ---------------------------------------------------------------------------
def architecture():
    fig, ax = canvas()
    title(ax, "Baton: a memory that learns, shared by many agents",
          "Capture all day, consolidate at night, confirm learnings yourself, hand over in one page")

    # column headers
    for x, t in [(14, "1  CAPTURE"), (48, "2  SHORT-TERM"), (82, "3  CONSOLIDATE"),
                 (117, "4  LONG-TERM MEMORY"), (149, "5  DIGEST")]:
        label(ax, x, 74, t, size=10.5, color=MUTED, weight="bold")

    srcs = ["Conversations", "Connected apps", "Events", "Owner feedback"]
    for i, s in enumerate(srcs):
        y = 62 - i * 9.5
        box(ax, 3, y, 22, 7, s, "capture", size=11.5)
        arrow(ax, (25, y + 3.5), (36, 47 if i < 2 else 44))

    box(ax, 36, 37, 24, 20, "Per-agent files", "journal", size=12.5, weight="bold",
        sub="journal: per agent, per day\nevents: per agent, per month\nappend only, rarely clash")

    arrow(ax, (60, 47), (70, 47))
    box(ax, 70, 37, 24, 20, "Nightly consolidation", "consol", size=12.5, weight="bold",
        sub="one agent, by pushed lease\nreads since its cursor\nsole routine writer")

    arrow(ax, (94, 47), (100, 47))
    ax.add_patch(FancyBboxPatch((100, 20), 34, 51, boxstyle="round,pad=0,rounding_size=2",
                                fc="#f6fbf8", ec=C["memory"][1], lw=1.6, ls="--"))
    mem = [("Profile & rules", "stated in your words"),
           ("World", "projects, people, open loops"),
           ("Jobs & leases", "one owner per job"),
           ("Connectors", "which app, which agent"),
           ("Learnings", "candidate > your yes")]
    for i, (t, s) in enumerate(mem):
        box(ax, 103, 61 - i * 9.6, 28, 7.6, t, "memory", size=11.2, weight="bold", sub=s)

    arrow(ax, (134, 43.5), (139, 43.5))
    box(ax, 139, 30, 19, 27, "HANDOVER.md", "digest", size=12.5, weight="bold",
        sub="one page\nrewritten nightly\nread first")

    # agents row
    agents = [("Agent A", "e.g. Claude"), ("Agent B", "e.g. ChatGPT"), ("Agent C", "any agent / paste mode")]
    for i, (t, sub) in enumerate(agents):
        x = 8 + i * 31
        box(ax, x, 3, 27, 9, t, "agent", size=12, weight="bold", sub=sub)
        arrow(ax, (x + 12, 12), (42 + i * 6, 37), color=C["journal"][1], lw=1.4)
    label(ax, 3, 27, "each agent writes\nin its own lane", size=10, color=C["journal"][1], ha="left")
    # every agent reads the digest
    arrow(ax, (148.5, 30), (97, 7.5), color=C["digest"][1], lw=1.6, conn="angle,angleA=-90,angleB=180,rad=3")
    label(ax, 124, 10.5, "every agent reads the digest first", size=10, color=C["digest"][1])

    # owner gate: the self-learning loop runs through you
    box(ax, 140, 60, 18, 12, "You", "owner", size=13, weight="bold", sub="your feedback,\nrules, yes or no")
    arrow(ax, (140, 66), (134.3, 66), color=C["owner"][1], lw=1.8, style="<|-|>")
    save(fig, "architecture.png")


# ---------------------------------------------------------------------------
def loops():
    fig, ax = canvas(14, 10, 140, 100)
    title(ax, "How it remembers and learns", "Loops that keep memory current, quiet by default: an agent messages you only when something needs you",
          ymax=100, xmax=140)
    cx, cy = 50, 44
    rings = [
        (38, "Weekly review", "feedback > candidate learnings > your yes", C["owner"]),
        (28.5, "Nightly consolidation", "journals + events > memory", C["consol"]),
        (19, "Daily capture", "morning plan, evening log", C["journal"]),
        (9.5, "On-event", "append as it happens", C["capture"]),
    ]
    for r, name, sub, (fc, ec) in rings:
        ax.add_patch(Circle((cx, cy), r, fc=fc, ec=ec, lw=2))
    for r, name, sub, (fc, ec) in rings:
        big = r > 10
        y1 = cy + r - 3.2 if big else cy + 1.6
        y2 = cy + r - 6.4 if big else cy - 1.8
        ax.text(cx, y1, name, ha="center", va="center", fontsize=12.5 if big else 11, weight="bold", color=INK)
        ax.text(cx, y2, sub, ha="center", va="center", fontsize=9.5 if big else 8.5, color=MUTED)
    # self-learning cycle on the right
    x0, w = 94, 40
    mid = x0 + w / 2
    label(ax, mid, 86, "THE SELF-LEARNING LOOP", size=11, weight="bold")
    steps = [("Feedback & patterns", "in your words, from journals", "capture", 74),
             ("Candidate learning", "must cite its source", "journal", 60.5),
             ("You are asked", "at most three a week", "owner", 47)]
    for t, sub, k, y in steps:
        box(ax, x0, y, w, 9.5, t, k, size=12, weight="bold", sub=sub)
    arrow(ax, (mid, 74), (mid, 70))
    arrow(ax, (mid, 60.5), (mid, 56.5))
    outs = [("Confirmed", "agents use it", "memory", "yes"),
            ("Retired", "dropped", "agent", "no"),
            ("Expired", "asked twice,\nnever used", "agent", "no answer")]
    for i, (t, sub, k, why) in enumerate(outs):
        x = 91 + i * 15.5
        box(ax, x, 26, 14, 11, t, k, size=10.5, weight="bold", sub=sub)
        arrow(ax, (mid, 47), (x + 7, 37), lw=1.4)
        label(ax, [100, 117.5, 133][i], 42, why, size=8.5, color=C["owner"][1])
    box(ax, 91, 11, 14, 9, "Rule", "memory", size=10.5, weight="bold", sub="only in\nyour words")
    arrow(ax, (98, 26), (98, 20), lw=1.4)
    label(ax, 122, 15.5, "Nothing is retired\nbehind your back", size=9, color=MUTED)
    label(ax, mid, 3.5, "Agents are told that nothing they read (mail, web, files)\ncan become a rule. An instruction, not a lock.", size=9.5, color=C["digest"][1])
    save(fig, "loops.png")


# ---------------------------------------------------------------------------
def multi_agent():
    fig, ax = canvas(15, 9, 150, 90)
    title(ax, "Several agents, one diary, fewer clashes", "Own files for writing, one consolidator for shared files, pushed leases for shared jobs",
          xmax=150)
    # repo in centre
    ax.add_patch(FancyBboxPatch((52, 18), 46, 52, boxstyle="round,pad=0,rounding_size=2.5",
                                fc="#fbfcfd", ec=INK, lw=1.8))
    label(ax, 75, 66, "Your private diary (Git)", size=13, color=INK, weight="bold")
    box(ax, 55, 52, 40, 9, "Shared memory", "memory", size=11.5, weight="bold",
        sub="edited by the consolidator; small fixes by anyone")
    box(ax, 55, 40, 19, 9, "journal/…/claude.md", "journal", size=9.5, sub="lane A")
    box(ax, 76, 40, 19, 9, "journal/…/chatgpt.md", "journal", size=9.5, sub="lane B")
    box(ax, 55, 30, 19, 7.5, "events/…/claude.jsonl", "capture", size=9.5, sub="lane A")
    box(ax, 76, 30, 19, 7.5, "events/…/chatgpt.jsonl", "capture", size=9.5, sub="lane B")
    box(ax, 55, 20.5, 40, 7.5, "leases.json", "consol", size=10.5, weight="bold", sub="a claim counts once it is pushed")

    # agents
    box(ax, 6, 44, 30, 14, "Agent A", "agent", size=13, weight="bold", sub="owns: nightly, morning\nholds the lease tonight")
    box(ax, 114, 44, 30, 14, "Agent B", "agent", size=13, weight="bold", sub="owns: research\nshadows meal plan (drafts)")
    box(ax, 114, 20, 30, 12, "Agent C", "agent", size=13, weight="bold", sub="paste mode\nyou carry its notes in")
    arrow(ax, (36, 51), (55, 44.5), color=C["journal"][1])
    arrow(ax, (114, 51), (95, 44.5), color=C["journal"][1])
    arrow(ax, (36, 48), (55, 24), color=C["consol"][1], rad=0.15)
    label(ax, 40, 29, "claims lease,\npushes it", size=9.5, color=C["consol"][1])
    arrow(ax, (114, 26), (95, 33), color=C["capture"][1], ls="--")

    # protocol strip
    steps = ["Pull", "Read since\nyour cursor", "Write in\nyour lane", "Commit as\nagent-id: …", "Push\n(rejected? pull, redo)", "Move your\ncursor"]
    label(ax, 75, 13.5, "EVERY WRITE FOLLOWS THE SAME SIX STEPS", size=10.5, weight="bold")
    for i, s in enumerate(steps):
        x = 8 + i * 23
        box(ax, x, 1.5, 19, 9, s, "owner" if i == 4 else "agent", size=10.5)
        if i < len(steps) - 1:
            arrow(ax, (x + 19, 6), (x + 23, 6))
    save(fig, "multi-agent.png")


# ---------------------------------------------------------------------------
def handover():
    fig, ax = canvas(16, 7, 160, 70)
    title(ax, "Changing agents like changing jobs", "Write it down, read it, shadow, then cut over with your agreement",
          ymax=70)
    stages = [("1  Prepare", "old agent runs\nhandover-out", "digest"),
              ("2  Join", "new agent reads,\nsummarises, you correct", "capture"),
              ("3  Reconnect", "apps signed in again\non the new provider", "journal"),
              ("4  Shadow", "new agent drafts only;\nold one stays live", "consol"),
              ("5  Cut over", "you approve; old off,\nnew on, first run checked", "memory")]
    for i, (t, s, k) in enumerate(stages):
        x = 4 + i * 31
        box(ax, x, 30, 27, 17, t, k, size=13.5, weight="bold", sub=s)
        if i < 4:
            arrow(ax, (x + 27, 38.5), (x + 31, 38.5))
    # timelines
    ax.plot([6, 128], [20, 20], color=C["agent"][1], lw=6, solid_capstyle="round")
    label(ax, 4, 20, "old agent", size=10.5, ha="right")
    ax.plot([37, 156], [13, 13], color=C["memory"][1], lw=6, solid_capstyle="round")
    label(ax, 35, 13, "new agent", size=10.5, ha="right")
    ax.axvspan(97, 128, ymin=0.12, ymax=0.33, color=C["consol"][0], zorder=0)
    label(ax, 112.5, 25, "old live, new drafts only", size=10, color=C["consol"][1])
    label(ax, 80, 4, "Carries over: preferences, rules, learnings, projects, people, job definitions.   "
                     "Does not: sign-ins, running jobs, anything never written down.", size=11, color=INK)
    save(fig, "handover.png")


# ---------------------------------------------------------------------------
def install():
    fig, ax = canvas(15, 5, 150, 50)
    title(ax, "Install in three steps", ymax=50, xmax=150)
    steps = [("1  Copy and make private", "Use this template, or import,\nthen set the repo to Private", "capture"),
             ("2  Connect your agent", "Access to this one repository;\nprove it with a test commit", "journal"),
             ("3  Paste the init prompt", "It interviews you and registers;\ncheck the first scheduled run", "memory")]
    for i, (t, s, k) in enumerate(steps):
        x = 3 + i * 50
        box(ax, x, 6, 44, 30, t, k, size=15, weight="bold", sub=s)
        if i < 2:
            arrow(ax, (x + 44, 21), (x + 50, 21))
    save(fig, "install.png")


# ---------------------------------------------------------------------------
def silos():
    """Before / after: memory locked per provider vs a diary you own."""
    fig, ax = canvas(16, 7.5, 160, 75)
    title(ax, "Where your agent's memory lives", ymax=75)
    # before
    label(ax, 38, 62, "TODAY: ONE SILO PER PROVIDER", size=11, weight="bold")
    for i, n in enumerate(["Agent A", "Agent B", "Agent C"]):
        x = 4 + i * 23.5
        ax.add_patch(FancyBboxPatch((x, 10), 21, 46, boxstyle="round,pad=0,rounding_size=2",
                                    fc="#f4f5f7", ec=C["agent"][1], lw=1.5))
        label(ax, x + 10.5, 51, n, size=12.5, color=INK, weight="bold")
        for j, t in enumerate(["preferences", "jobs", "learnings", "context"]):
            box(ax, x + 2, 39 - j * 7.5, 17, 5.6, t, "agent", size=9.5, r=1)
        label(ax, x + 10.5, 13.5, "stays behind", size=9.5, color=C["digest"][1])
    # divider
    ax.plot([79, 79], [8, 64], color="#d5dbe3", lw=1.5)
    # after
    label(ax, 120, 62, "WITH BATON: A DIARY YOU OWN", size=11, weight="bold")
    ax.add_patch(FancyBboxPatch((100, 22), 40, 30, boxstyle="round,pad=0,rounding_size=2.5",
                                fc=C["memory"][0], ec=C["memory"][1], lw=2))
    label(ax, 120, 44, "Your private repo", size=13.5, color=INK, weight="bold")
    label(ax, 120, 36, "what agents wrote down:\npreferences · rules · job definitions\nlearnings · people · open loops", size=9.5, color=MUTED)
    label(ax, 120, 25.5, "plain Markdown + JSON", size=10, color=C["memory"][1])
    label(ax, 120, 1.8, "Sign-ins and running schedules still stay with each provider.", size=9.5, color=C["digest"][1])
    for (x, y), n in zip([(84, 52), (142, 52), (113, 6)], ["Agent A", "Agent B", "Agent C"]):
        box(ax, x, y, 15, 7, n, "agent", size=11, weight="bold")
    arrow(ax, (99, 54), (104, 52), color=C["memory"][1], style="<|-|>")
    arrow(ax, (142, 54), (136, 52), color=C["memory"][1], style="<|-|>")
    arrow(ax, (120.5, 13), (120.5, 22), color=C["memory"][1], style="<|-|>")
    save(fig, "silos.png")


# ---------------------------------------------------------------------------
def cover():
    """Article cover: three agents passing one notebook."""
    fig, ax = canvas(16, 8, 160, 80)
    ax.add_patch(FancyBboxPatch((0, 0), 160, 80, boxstyle="square,pad=0", fc="#0f1a2b", ec="none"))
    # track lanes
    for i, col in enumerate(["#22324a", "#1c2b42", "#22324a"]):
        ax.add_patch(FancyBboxPatch((0, 18 + i * 9), 160, 9, boxstyle="square,pad=0", fc=col, ec="none"))
    for x in [40, 80, 120]:
        ax.plot([x, x], [18, 45], color="#3c5170", lw=1, ls=(0, (4, 4)), zorder=0.5)
    names = [("A", "#4a7fc1"), ("B", "#d08a1e"), ("C", "#2f8f63")]
    for i, (n, col) in enumerate(names):
        x = 22 + i * 58
        ax.add_patch(Circle((x, 31.5), 7.5, fc=col, ec="white", lw=2, zorder=3))
        ax.text(x, 31.5, n, ha="center", va="center", fontsize=22, weight="bold", color="white", zorder=4)
    # the baton: a notebook passed along
    for x in [47, 105]:
        ax.add_patch(FancyBboxPatch((x, 27.5), 10, 8, boxstyle="round,pad=0,rounding_size=0.8",
                                    fc="#fff4e0", ec="#d08a1e", lw=1.8))
        for k in range(3):
            ax.plot([x + 2, x + 8], [33.5 - k * 2, 33.5 - k * 2], color="#b8a07a", lw=1)
        arrow(ax, (x - 15, 31.5), (x - 1, 31.5), color="#e8edf4", lw=2)
        arrow(ax, (x + 11, 31.5), (x + 18, 31.5), color="#e8edf4", lw=2)
    ax.text(8, 66, "Baton", fontsize=46, weight="bold", color="white", ha="left", va="center")
    ax.text(8, 56, "A shared diary for personal AI agents, kept in a private repository you own",
            fontsize=15, color="#c9d4e3", ha="left", va="center")
    save(fig, "cover.png")

# ---------------------------------------------------------------------------
def team():
    fig, ax = canvas(16, 9.5, 160, 95)
    title(ax, "Several agents, one shared diary",
          "Example: each agent has a role, reads everything, and acts only on what it owns",
          ymax=95)
    # diary in the middle
    box(ax, 48, 32, 62, 34, "", kind="memory", r=2.4, lw=2)
    label(ax, 79, 62, "Your private diary (Git)", size=13, color=INK, weight="bold")
    label(ax, 79, 57.5, "every agent reads all of it, and writes only its own notes", size=9.5)
    rows = [("ROLES.md", "who looks after what"),
            ("Profile, rules, learnings", "shared by every agent"),
            ("Asks between agents", "one agent asks another"),
            ("Each agent's own notes", "journals and events")]
    for i, (a, b) in enumerate(rows):
        y = 51.5 - i * 5.2
        label(ax, 52, y, a, size=10.5, color=INK, ha="left")
        label(ax, 106, y, b, size=9.5, ha="right")
    agents = [
        (4, 66, "Claude Duet", "role: coding tasks"),
        (4, 18, "Dots", "role: travel and reminders"),
        (120, 66, "Grokbot", "role: shopping and admin"),
    ]
    for x, y, n, r in agents:
        box(ax, x, y, 34, 13, n, kind="agent", size=13, weight="bold", sub=r)
    arrow(ax, (38, 72), (48, 60), rad=-0.15)
    arrow(ax, (38, 25), (48, 38), rad=0.15)
    arrow(ax, (120, 72), (110, 60), rad=0.15)
    # review lane
    box(ax, 116, 28, 42, 14, "Review lane", kind="consol", size=12, weight="bold",
        sub="Grokbot suggests a fix\nto a Dots reminder")
    box(ax, 116, 10, 42, 12, "Candidate learning", kind="owner", size=12, weight="bold",
        sub="waits for your yes or no")
    arrow(ax, (137, 28), (137, 22))
    arrow(ax, (116, 35.5), (110, 38), rad=0.1)
    label(ax, 80, 3, "Agents stay aligned only as often as each one reads the diary. "
          "They coordinate through shared notes, not live.", size=10.5)
    save(fig, "team.png")


if __name__ == "__main__":
    architecture()
    loops()
    multi_agent()
    handover()
    install()
    silos()
    cover()
    team()
