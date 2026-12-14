"""
Draws the Baton diagrams in docs/images/. Needs matplotlib (a dev dependency only;
the diary itself has no dependencies).

    python docs/images/src/make_diagrams.py

Style: an editorial look on warm paper. Ink lines, white nodes, one tangerine
accent for the one thing to see first, serif titles, sans node names, mono for
file paths. No shadows, no pastel fills, square-ish corners, straight connectors.
Fonts: Instrument Serif and JetBrains Mono (both SIL OFL, from Google Fonts) and
Inter. Missing fonts fall back to DejaVu.
"""
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.patches import FancyBboxPatch, Rectangle, Circle  # noqa: E402

OUT = Path(__file__).resolve().parent.parent

PAPER = "#f6f4ee"
WHITE = "#fffdf8"
INK = "#151515"
MUTED = "#5a6475"
HAIR = "#b9b6ad"
ACCENT = "#c2410c"
ACCENT_SOFT = "#fbe9df"

SERIF = ["Instrument Serif", "DejaVu Serif"]
SANS = ["Inter", "DejaVu Sans"]
MONO = ["JetBrains Mono", "DejaVu Sans Mono"]

# Draw on a smaller page than the layout grid, so text reads larger once the
# figure is scaled to the width of an article column.
SCALE = 0.8


# --------------------------------------------------------------------------- helpers
def canvas(w, h):
    """w, h in inches; one unit on the axes is a tenth of an inch."""
    fig = plt.figure(figsize=(w * SCALE, h * SCALE), dpi=200)
    ax = fig.add_axes([0, 0, 1, 1])
    ax.set_xlim(0, w * 10)
    ax.set_ylim(0, h * 10)
    ax.axis("off")
    fig.patch.set_facecolor(PAPER)
    ax.set_facecolor(PAPER)
    return fig, ax


def text(ax, x, y, s, size=10, color=INK, family=SANS, weight="normal", style="normal",
         ha="left", va="center", **kw):
    ax.text(x, y, s, fontsize=size, color=color, family=family, weight=weight, style=style,
            ha=ha, va=va, linespacing=1.35, **kw)


def heading(ax, fig_no, title, sub=None):
    top = ax.get_ylim()[1]
    text(ax, 6, top - 5, f"FIG. {fig_no}", size=8.5, color=ACCENT, family=MONO, weight="bold")
    text(ax, 6, top - 11, title, size=24, family=SERIF)
    if sub:
        text(ax, 6, top - 17, sub, size=10.5, color=MUTED)


def node(ax, x, y, w, h, title, sub=None, path=None, accent=False, fill=WHITE, size=11,
         center=False):
    ec = ACCENT if accent else INK
    lw = 1.6 if accent else 0.9
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=0.8",
                                fc=ACCENT_SOFT if accent else fill, ec=ec, lw=lw, zorder=3))
    lines = [(title, dict(size=size, weight="semibold", family=SANS, color=INK))]
    if sub:
        lines.append((sub, dict(size=size - 0.5, family=SERIF, style="italic",
                                color=ACCENT if accent else MUTED)))
    if path:
        lines.append((path, dict(size=size - 3, family=MONO, color=MUTED)))
    n = len(lines)
    gap = min(h / (n + 1), 3.4)
    start = y + h / 2 + gap * (n - 1) / 2
    for i, (s, kw) in enumerate(lines):
        if center:
            text(ax, x + w / 2, start - i * gap, s, ha="center", zorder=4, **kw)
        else:
            text(ax, x + 1.8, start - i * gap, s, zorder=4, **kw)


def band(ax, x, y, w, h, label=None, color=HAIR):
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=0.6",
                                fc="none", ec=color, lw=0.9, ls=(0, (3, 2.5)), zorder=1))
    if label:
        text(ax, x + 1.5, y + h - 2.2, label.upper(), size=7.5, color=MUTED, family=MONO,
             weight="bold", zorder=2)


def path(ax, pts, color=INK, lw=0.9, dashed=False, arrow=True, z=2):
    xs, ys = zip(*pts)
    ax.plot(xs, ys, color=color, lw=lw, ls=(0, (3, 2.5)) if dashed else "-",
            solid_capstyle="butt", zorder=z)
    if arrow:
        ax.annotate("", xy=pts[-1], xytext=pts[-2],
                    arrowprops=dict(arrowstyle="-|>,head_length=0.55,head_width=0.28",
                                    color=color, lw=lw, shrinkA=0, shrinkB=0), zorder=z)


def note(ax, x, y, s, size=9.5, color=MUTED, **kw):
    text(ax, x, y, s, size=size, color=color, family=SERIF, style="italic", **kw)


def save(fig, name):
    fig.savefig(OUT / name, facecolor=PAPER, dpi=200)
    plt.close(fig)
    print("wrote", OUT / name)


# --------------------------------------------------------------------------- 1. architecture
def architecture():
    fig, ax = canvas(16, 9)
    heading(ax, 1, "How Baton works, in five parts",
            "What each part is for, in one line. Every agent reads the same diary.")
    band(ax, 4, 10, 26, 54, "1  Capture")
    for i, (t, s) in enumerate([("Conversations", "what you tell it"),
                                ("Connected apps", "calendar, mail, tasks"),
                                ("Your feedback", "\"don't do that again\""),
                                ("Job runs", "what ran, what failed")]):
        node(ax, 6, 49 - i * 11.5, 22, 9.5, t, s, size=10)
    band(ax, 36, 10, 28, 54, "2  Each agent's own notes")
    node(ax, 38, 38, 24, 18, "Journal", "the scratchpad", "journal/<day>/<agent>.md", size=10.5)
    node(ax, 38, 14, 24, 18, "Activity log", "the record of what ran", "events/<month>/<agent>.jsonl",
         size=10.5)
    node(ax, 70, 28, 26, 18, "Consolidation", "the heart of it", "nightly, one agent by lease",
         accent=True, size=10.5)
    band(ax, 102, 4, 32, 60, "3  Long-term memory")
    mem = [("Profile and rules", "this is the memory", "profile/"),
           ("Roles and jobs", "who does what", "agents/  jobs/"),
           ("Projects and people", "what is going on", "world/"),
           ("Feedback", "where your feedback goes", "feedback/"),
           ("Learnings", "where it gets better", "learnings/")]
    for i, (t, s, p) in enumerate(mem):
        node(ax, 104, 50 - i * 11.2, 28, 9.8, t, s, p, size=10)
    node(ax, 140, 28, 18, 18, "HANDOVER.md", "the first page", center=True, size=10)
    text(ax, 140, 49, "4  DIGEST", size=7.5, color=MUTED, family=MONO, weight="bold")
    for yy in (53.75, 42.25, 30.75, 19.25):
        tgt = 47 if yy > 25 else 23
        path(ax, [(28, yy), (33, yy), (33, tgt), (38, tgt)])
    path(ax, [(62, 47), (66, 47), (66, 40), (70, 40)])
    path(ax, [(62, 23), (66, 23), (66, 34), (70, 34)])
    path(ax, [(96, 37), (102, 37)])
    path(ax, [(134, 37), (140, 37)])
    text(ax, 140, 18, "5  AGENTS", size=7.5, color=MUTED, family=MONO, weight="bold")
    note(ax, 140, 12, "Every agent reads\nthe digest first,\nthen works in its role.", size=10,
         color=INK, va="center")
    path(ax, [(149, 28), (149, 21)], dashed=True)
    save(fig, "architecture.png")


# --------------------------------------------------------------------------- 2. loops
def loops():
    fig, ax = canvas(15, 8)
    heading(ax, 5, "How it remembers, and how it learns",
            "Quiet rhythms keep memory current. Once a week, feedback becomes learning, and you decide.")
    band(ax, 4, 45, 142, 13, "Rhythms")
    rh = [("As it happens", "notes and log lines"), ("Every morning", "plan the day"),
          ("Every evening", "log what happened"), ("Every night", "consolidate"),
          ("Every week", "review and learn")]
    for i, (t, s) in enumerate(rh):
        x = 8 + i * 28
        ax.add_patch(Circle((x, 50), 0.9, color=ACCENT if i == 4 else INK, zorder=3))
        text(ax, x + 2.2, 51.6, t, size=10, weight="semibold")
        note(ax, x + 2.2, 48.3, s, size=9.5)
        if i < 4:
            ax.plot([x + 19, x + 26], [50, 50], color=HAIR, lw=0.9)
    node(ax, 4, 22, 25, 14, "Feedback and reviews", "yours, or another agent's",
         size=10)
    node(ax, 34, 22, 24, 14, "Candidate learning", "always with its source", size=10)
    node(ax, 63, 22, 22, 14, "You are asked", "a few yes or no questions", accent=True, size=10)
    node(ax, 94, 32, 24, 9, "Confirmed", "dated, with your words", size=10)
    node(ax, 94, 20, 24, 9, "Retired", "you said no", size=10)
    node(ax, 94, 8, 24, 9, "Expired", "no answer twice", size=10)
    node(ax, 124, 32, 22, 9, "Standing rule", "only in your words", size=10)
    path(ax, [(29, 29), (34, 29)])
    path(ax, [(58, 29), (63, 29)])
    path(ax, [(85, 29), (89, 29), (89, 36.5), (94, 36.5)])
    path(ax, [(89, 29), (89, 24.5), (94, 24.5)])
    path(ax, [(89, 24.5), (89, 12.5), (94, 12.5)])
    path(ax, [(118, 36.5), (124, 36.5)], dashed=True)
    for lbl, yy in (("yes", 38.3), ("no", 26.3), ("none", 14.3)):
        text(ax, 90, yy, lbl, size=7.5, family=MONO, color=MUTED)
    note(ax, 124, 22, "Nothing is retired behind\nyour back. If behaviour seems\nto contradict a rule, it asks.",
         size=10)
    note(ax, 4, 3.5, "An agent following a prompt and writing to files, not model training. "
         "The gate is an instruction agents follow, not a lock the repository enforces.", size=10)
    save(fig, "loops.png")


# --------------------------------------------------------------------------- 3. team
LOGOS = Path(__file__).resolve().parent / "logos"


def agent(ax, x, y, w, h, initial, name, role, extra, logo=None):
    """An agent card with the product's icon, or a plain letter badge if the icon file
    is missing. Icons belong to their owners; see src/logos/README.md."""
    ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=0.8",
                                fc=WHITE, ec=INK, lw=0.9, zorder=3))
    cx, cy = x + 6, y + h - 6.2
    icon = LOGOS / logo if logo else None
    if icon and icon.exists():
        xl, yl = ax.get_xlim(), ax.get_ylim()
        r = 3.8
        ax.imshow(plt.imread(icon), extent=(cx - r, cx + r, cy - r, cy + r), aspect="auto",
                  interpolation="lanczos", zorder=5)
        ax.set_xlim(*xl)
        ax.set_ylim(*yl)
    else:
        ax.add_patch(Circle((cx, cy), 3.4, fc=PAPER, ec=INK, lw=1.0, zorder=4))
        text(ax, cx, cy - 0.2, initial, size=15, family=SERIF, ha="center", zorder=5)
    text(ax, x + 11.5, cy + 1.8, name, size=11.5, weight="semibold", zorder=5)
    text(ax, x + 11.5, cy - 1.9, role, size=11, family=SERIF, style="italic", color=MUTED,
         zorder=5)
    text(ax, x + 2.2, y + 3.0, extra, size=8.5, family=MONO, color=MUTED, zorder=5)


def team():
    fig, ax = canvas(16, 10)
    heading(ax, 2, "Several agents, one shared diary",
            "Example roles. Every agent reads everything and acts only on what it owns.")
    band(ax, 50, 24, 60, 50, "Your private diary")
    rows = [("ROLES.md", "who looks after what"),
            ("JOBS.md", "each job, its owner and its backup"),
            ("Profile, rules, learnings", "shared by every agent"),
            ("Asks and reviews", "notes from one agent to another"),
            ("Activity log", "what ran, failed or was covered")]
    for i, (a, b) in enumerate(rows):
        y = 64 - i * 8.5
        text(ax, 53, y, a, size=10.5, weight="semibold")
        note(ax, 107, y, b, size=10.5, ha="right")
        if i < 4:
            ax.plot([53, 107], [y - 4.25, y - 4.25], color=HAIR, lw=0.6)
    agents = [(6, 56, "C", "Claude Duet", "coding tasks", "backup for the morning brief",
               "claude-duet.png"),
              (6, 32, "D", "Dots", "travel and reminders", "owns the morning brief", "dots.png"),
              (120, 56, "G", "Grokbot", "shopping and admin", "reviews Dots' reminders",
               "grokbot.png"),
              (120, 32, "M", "Muse", "new, on trial", "shadows a job, draft-only", "muse.png")]
    for x, y, i, n, r, extra, logo in agents:
        agent(ax, x, y, 34, 17, i, n, r, extra, logo)
    for yy in (64.5, 40.5):
        path(ax, [(40, yy), (50, yy)])
        path(ax, [(120, yy), (110, yy)])
    node(ax, 70, 4, 34, 12, "Review", "a suggested fix to a reminder", size=10.5)
    node(ax, 120, 4, 34, 12, "Candidate learning", "waits for your yes or no", accent=True,
         size=10.5)
    path(ax, [(87, 16), (87, 24)])
    path(ax, [(104, 10), (120, 10)])
    note(ax, 6, 12, "Agents are only as current as how often\n"
         "each one reads the diary. They coordinate\nthrough shared notes, not live.",
         size=10.5)
    save(fig, "team.png")


# --------------------------------------------------------------------------- 4. covering
def covering():
    fig, ax = canvas(16, 8.5)
    heading(ax, 3, "Covering for each other",
            "Example: Dots owns the morning brief. Claude Duet is its backup and checks at 07:20.")
    lanes = [("Dots", "owner"), ("Diary", "activity log"), ("Claude Duet", "backup"), ("You", "")]
    top = 60
    lh = 12
    yl = lambda i: top - i * lh - lh / 2  # noqa: E731
    ax.plot([4, 156], [top, top], color=HAIR, lw=0.7)
    for i, (n, r) in enumerate(lanes):
        y = top - (i + 1) * lh
        ax.plot([4, 156], [y, y], color=HAIR, lw=0.7)
        text(ax, 5, yl(i) + 1.6, n, size=11, weight="semibold")
        if r:
            text(ax, 5, yl(i) - 2, r, size=8, family=MONO, color=MUTED)
    for t, x in (("04:00", 32), ("07:00", 62), ("07:20", 88), ("07:25", 118), ("later", 146)):
        text(ax, x, top + 2.6, t, size=8.5, family=MONO, color=MUTED, ha="center")
        ax.plot([x, x], [top - 4 * lh, top], color=HAIR, lw=0.5, ls=(0, (1, 3)), zorder=0)
    node(ax, 22, yl(0) - 4.5, 20, 9, "Scheduled run", "fails or never starts", size=9.5)
    node(ax, 52, yl(1) - 4.5, 20, 9, "No success", "for today's brief", size=9.5)
    node(ax, 76, yl(2) - 4.5, 24, 9, "Check at 07:20", "claims today's run", size=9.5)
    node(ax, 106, yl(2) - 4.5, 24, 9, "Runs the job", "exactly as JOBS.md says", accent=True,
         size=9.5)
    node(ax, 106, yl(3) - 4.5, 24, 9, "Brief arrives", "as on any other day", size=9.5)
    node(ax, 106, yl(1) - 4.5, 24, 9, "run.covered", "on behalf of Dots, plus an ask", size=9.5)
    node(ax, 136, yl(0) - 4.5, 20, 9, "Dots reads the ask", "fixes its schedule", size=9.5)
    path(ax, [(32, yl(0) - 4.5), (32, yl(1)), (52, yl(1))], dashed=True)
    path(ax, [(62, yl(1) - 4.5), (62, yl(2)), (76, yl(2))])
    path(ax, [(100, yl(2)), (106, yl(2))])
    path(ax, [(118, yl(2) - 4.5), (118, yl(3) + 4.5)])
    path(ax, [(118, yl(2) + 4.5), (118, yl(1) - 4.5)])
    path(ax, [(130, yl(1)), (146, yl(1)), (146, yl(0) - 4.5)], dashed=True)
    note(ax, 4, 4.5, "Only for jobs you gave a backup. The backup claims today's run first, so a late owner and the backup cannot both do it,\n"
         "and it does only what the job already does: same steps, same recipients, nothing new and nothing that spends money.",
         size=10)
    save(fig, "covering.png")


# --------------------------------------------------------------------------- 5. data model
def data_model():
    fig, ax = canvas(16, 9.5)
    heading(ax, 4, "What the diary stores, and how it grows",
            "Plain files in one repository, grouped by how fast they grow.")
    band(ax, 4, 34, 76, 38, "Small, changes slowly")
    band(ax, 4, 4, 76, 26, "Fixed size, rewritten")
    band(ax, 84, 30, 72, 42, "Grows every day")

    def ent(x, y, w, h, name, fields, file, accent=False):
        ax.add_patch(FancyBboxPatch((x, y), w, h, boxstyle="round,pad=0,rounding_size=0.6",
                                    fc=ACCENT_SOFT if accent else WHITE,
                                    ec=ACCENT if accent else INK, lw=1.4 if accent else 0.9,
                                    zorder=3))
        ax.plot([x, x + w], [y + h - 4.5, y + h - 4.5], color=HAIR, lw=0.7, zorder=4)
        text(ax, x + 1.5, y + h - 2.2, name, size=10.5, weight="semibold", zorder=5)
        text(ax, x + w - 1.5, y + h - 2.2, file, size=7.5, family=MONO, color=MUTED, ha="right",
             zorder=5)
        for i, f in enumerate(fields):
            text(ax, x + 1.5, y + h - 7 - i * 2.9, f, size=8, family=MONO, color=INK, zorder=5)

    ent(6, 52, 23, 16, "Agent", ["id, provider", "status", "cursor"], "agents/")
    ent(31, 52, 23, 16, "Role", ["agent", "looks after", "reviews, covers"], "ROLES.md")
    ent(56, 52, 22, 16, "Job", ["id, owner", "backup, check by", "status, stop"], "JOBS.md")
    ent(6, 36, 23, 13, "Rule", ["your words", "date stated"], "profile/")
    ent(31, 36, 23, 13, "Learning", ["text, source", "status, decided"], "learnings/")
    ent(56, 36, 22, 13, "Connector", ["app, agent", "no credentials"], "connectors/")
    ent(6, 10, 36, 16, "Digest", ["who you are, rules", "who does what, what's open",
                                  "last verified refresh"], "HANDOVER.md")
    ent(46, 10, 32, 16, "Lease", ["job or job@date", "agent, until"], "leases.json")
    ent(86, 46, 34, 22, "Run (activity log)", ["ts, agent, type, job", "run: job@date",
                                               "status, summary", "on_behalf_of"], "events/",
        accent=True)
    ent(122, 46, 32, 22, "Journal entry", ["morning, evening", "feedback", "asks and reviews"],
        "journal/")
    ent(122, 33, 32, 10, "Feedback", ["date, agent, your words"], "feedback/")
    ent(86, 33, 34, 10, "Monthly summary", ["runs per job, failures"], "SUMMARY.md")
    path(ax, [(29, 60), (31, 60)], arrow=False)
    path(ax, [(54, 60), (56, 60)], arrow=False)
    path(ax, [(78, 60), (86, 60)])
    text(ax, 82, 64, "1 : many", size=7.5, family=MONO, color=MUTED, ha="center")
    path(ax, [(138, 33), (138, 31.5), (42.5, 31.5), (42.5, 36)], dashed=True)
    text(ax, 46, 33, "feedback and reviews become candidate learnings", size=7.5, family=MONO,
         color=MUTED)
    path(ax, [(103, 46), (103, 43)])
    path(ax, [(138, 46), (138, 43)])
    band(ax, 84, 4, 72, 22, "Managing growth")
    lines = ["Three agents write roughly 15 log lines a day: about 5,500 a year, around 1 MB.",
             "Git handles that for years. Agents read the last 30 days, not everything.",
             "Each month, a short SUMMARY.md rolls up the month's runs and failures.",
             "After 12 months, old journals and logs move to archive/. Git keeps all history.",
             "If it ever grows large, build a local index from the files. The files stay the truth."]
    for i, s in enumerate(lines):
        text(ax, 86.5, 19.5 - i * 3.3, s, size=8.4, color=INK)
    save(fig, "data-model.png")


# --------------------------------------------------------------------------- 6. multi-agent sync
def multi_agent():
    fig, ax = canvas(16, 7)
    heading(ax, 6, "Keeping out of each other's way",
            "Own files for each agent, small edits to shared files, and a pushed claim before a shared job.")
    steps = [("Pull", "get the latest"), ("Read", "since your cursor"),
             ("Write", "in your own files"), ("Commit", "with your name"),
             ("Push", "if rejected, pull and re-check"), ("Move cursor", "to what you read")]
    for i, (t, s) in enumerate(steps):
        x = 6 + i * 25
        node(ax, x, 30, 22, 12, f"{i + 1}  {t}", s, size=10)
        if i < 5:
            path(ax, [(x + 22, 36), (x + 25, 36)])
    band(ax, 6, 3, 147, 22, "A claim on a shared job")
    node(ax, 10, 7, 40, 11, "Agent A", "claims the job and pushes: accepted", size=10)
    node(ax, 58, 7, 40, 11, "Agent B", "claims a moment later: rejected", size=10)
    node(ax, 106, 7, 43, 11, "Agent B pulls", "sees A's claim and stands down", accent=True,
         size=10)
    path(ax, [(50, 12.5), (58, 12.5)], dashed=True)
    path(ax, [(98, 12.5), (106, 12.5)])
    save(fig, "multi-agent.png")


# --------------------------------------------------------------------------- 7. handover
def handover():
    fig, ax = canvas(16, 6.5)
    heading(ax, 7, "Handing over, like a job handover",
            "One agent takes over another's role. The old one stays live until you cut over.")
    stages = [("Prepare", "old agent writes it all down"), ("Join", "new agent reads, you correct"),
              ("Reconnect", "you sign in again"), ("Shadow", "new agent drafts only"),
              ("Cut over", "old off, new on, first run checked")]
    for i, (t, s) in enumerate(stages):
        x = 6 + i * 30
        node(ax, x, 30, 27, 12, f"{i + 1}  {t}", s, accent=(i == 4), size=10.5)
        if i < 4:
            path(ax, [(x + 27, 36), (x + 30, 36)])
    ax.add_patch(Rectangle((6, 21), 141, 1.8, color=INK, lw=0))
    text(ax, 6, 25, "old agent: live", size=8.5, family=MONO, color=MUTED)
    ax.add_patch(Rectangle((66, 13), 58, 1.8, fc="none", ec=INK, lw=0.8, hatch="////"))
    text(ax, 66, 17, "new agent: drafts only", size=8.5, family=MONO, color=MUTED)
    ax.add_patch(Rectangle((126, 13), 30, 1.8, color=ACCENT, lw=0))
    text(ax, 126, 17, "new agent: live", size=8.5, family=MONO, color=ACCENT)
    note(ax, 6, 5, "If the first live run goes wrong, switch the old job back on. If the old account is gone, revoke its access to the repository first.",
         size=10)
    save(fig, "handover.png")


# --------------------------------------------------------------------------- 8. install
def install():
    fig, ax = canvas(15, 4.6)
    heading(ax, 8, "Set it up in three steps")
    steps = [("Make a private copy", "use this template, set it to Private"),
             ("Connect one agent", "prove it can write with a test commit"),
             ("Paste the init prompt", "then check the first scheduled run")]
    for i, (t, s) in enumerate(steps):
        x = 6 + i * 48
        node(ax, x, 5, 43, 14, f"{i + 1}  {t}", s, accent=(i == 1), size=11)
        if i < 2:
            path(ax, [(x + 43, 12), (x + 48, 12)])
    save(fig, "install.png")


# --------------------------------------------------------------------------- 9. silos
def silos():
    fig, ax = canvas(16, 7.5)
    heading(ax, 9, "What moves, and what stays behind",
            "Without a shared diary, each provider keeps its own context. With one, what agents write down is yours.")
    band(ax, 4, 5, 68, 50, "Without a shared diary")
    for i, n in enumerate(["Agent A", "Agent B", "Agent C"]):
        x = 8 + i * 21.5
        node(ax, x, 26, 19, 20, n, "its own memory", "prefs, jobs", size=10)
    note(ax, 8, 14, "Switch, lose an account or add a second agent,\nand that context stays where it was.",
         size=10.5)
    ax.plot([79, 79], [5, 55], color=HAIR, lw=0.8)
    band(ax, 86, 5, 70, 50, "With Baton")
    for i, n in enumerate(["Agent A", "Agent B", "Agent C"]):
        x = 90 + i * 22
        node(ax, x, 41, 18, 8, n, center=True, size=10)
        path(ax, [(x + 9, 41), (x + 9, 35)])
    node(ax, 90, 19, 62, 16, "Your private diary",
         "preferences, rules, learnings, jobs, roles, activity", accent=True, size=11)
    note(ax, 90, 11, "Stays with each provider: sign-ins, running schedules,\nanything an agent never wrote down.",
         size=10)
    save(fig, "silos.png")


# --------------------------------------------------------------------------- 10. cover
def cover():
    fig, ax = canvas(16, 8)
    text(ax, 8, 66, "BATON  ·  v0.4", size=9, color=ACCENT, family=MONO, weight="bold")
    text(ax, 8, 50, "Baton", size=66, family=SERIF)
    text(ax, 8, 35, "A shared diary for personal AI agents,", size=22, family=SERIF, style="italic")
    text(ax, 8, 28, "kept in a private repository you own.", size=22, family=SERIF, style="italic")
    text(ax, 8, 12, "memory  ·  feedback  ·  learnings  ·  roles  ·  covering  ·  handover", size=10,
         family=MONO, color=MUTED)
    ax.add_patch(FancyBboxPatch((106, 18), 34, 42, boxstyle="round,pad=0,rounding_size=0.8",
                                fc=WHITE, ec=INK, lw=1.2, zorder=3))
    ax.add_patch(Rectangle((108.5, 18), 0.9, 42, color=ACCENT, lw=0, zorder=4))
    for i in range(9):
        ax.plot([112, 136], [53 - i * 3.8, 53 - i * 3.8], color=HAIR, lw=0.7, zorder=4)
    for (cx, cy, lbl, tx, ty) in ((92, 64, "A", 106, 52), (154, 46, "B", 140, 40),
                                  (93, 14, "C", 106, 26)):
        ax.add_patch(Circle((cx, cy), 3.2, fc=PAPER, ec=INK, lw=1.0, zorder=3))
        text(ax, cx, cy, lbl, size=10, family=MONO, ha="center", zorder=4)
        ax.plot([cx, tx], [cy, ty], color=INK, lw=0.8, zorder=2)
    save(fig, "cover.png")


if __name__ == "__main__":
    architecture()
    loops()
    team()
    covering()
    data_model()
    multi_agent()
    handover()
    install()
    silos()
    cover()
