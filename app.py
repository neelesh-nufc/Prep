"""Interview Prep Hub: browse topics, attach cheatsheet images, write experience stories, revise daily.

Run:  streamlit run app.py

Data layout (created automatically):
  <folder>/cheatsheets/<NN>/*.png   images attached to topic NN
  prep_data.json                    status, notes, stories and revision history per topic
"""

import json
import re
import shutil
from datetime import date, timedelta
from pathlib import Path

import streamlit as st

ROOT = Path(__file__).parent
DATA_FILE = ROOT / "prep_data.json"
IMG_EXT = {".png", ".jpg", ".jpeg", ".gif", ".webp"}
STATUSES = ["Yet to Start", "In Progress", "Ready"]
STATUS_ICON = {"Yet to Start": "🔴", "In Progress": "🟡", "Ready": "🟢"}
# Spaced-repetition intervals in days, indexed by revision level
INTERVALS = [1, 2, 4, 7, 14, 30, 60]

STORY_TEMPLATE = """**Situation:**

**Task:**

**Action:**

**Result (numbers!):**

**What I'd do differently / follow-ups:**
"""

st.set_page_config(page_title="Interview Prep Hub", page_icon="📚", layout="wide")


# ---------- data ----------

def load_data():
    if DATA_FILE.exists():
        return json.loads(DATA_FILE.read_text())
    return {}


def save_data():
    DATA_FILE.write_text(json.dumps(st.session_state.data, indent=2))


def folders():
    return sorted(p for p in ROOT.iterdir() if p.is_dir() and (p / "Topics.md").exists())


def folder_label(folder):
    # "2_High_LLM_RAG_Agents" -> "2 · LLM RAG Agents (High)"
    parts = folder.name.split("_")
    if len(parts) >= 3 and parts[0].isdigit():
        return f"{parts[0]} · {' '.join(parts[2:])} ({parts[1]})"
    return folder.name


@st.cache_data
def parse_topics(path: str, mtime: float):
    """Parse Topics.md into [{num, section, title, prompt}]."""
    topics, section, current = [], "", None
    in_code = False
    for line in Path(path).read_text().splitlines():
        if line.startswith("```"):
            in_code = not in_code
            continue
        if in_code:
            if current is not None:
                current["prompt"] += line + "\n"
            continue
        if line.startswith("## "):
            section = line[3:].strip()
        elif m := re.match(r"^### (\d+)\.\s+(.*)", line):
            current = {"num": int(m.group(1)), "section": section, "title": m.group(2).strip(), "prompt": ""}
            topics.append(current)
    return topics


def get_topics(folder):
    p = folder / "Topics.md"
    return parse_topics(str(p), p.stat().st_mtime)


@st.cache_data
def tracker_statuses(path: str, mtime: float):
    """Read initial statuses from Tracker.xlsx (topic # -> status)."""
    try:
        import openpyxl
        ws = openpyxl.load_workbook(path, read_only=True).active
        return {r[0]: r[3] for r in ws.iter_rows(min_row=11, values_only=True) if isinstance(r[0], int)}
    except Exception:
        return {}


def key(folder, num):
    return f"{folder.name}::{num}"


def rec(folder, num):
    """Get (and lazily create) the stored record for a topic."""
    data = st.session_state.data
    k = key(folder, num)
    if k not in data:
        tp = folder / "Tracker.xlsx"
        initial = tracker_statuses(str(tp), tp.stat().st_mtime).get(num) if tp.exists() else None
        data[k] = {"status": initial if initial in STATUSES else "Yet to Start",
                   "notes": "", "story": "", "level": 0, "last_revised": None, "history": []}
    return data[k]


def img_dir(folder, num):
    return folder / "cheatsheets" / f"{num:02d}"


def topic_images(folder, num):
    d = img_dir(folder, num)
    return sorted(p for p in d.iterdir() if p.suffix.lower() in IMG_EXT) if d.exists() else []


def unassigned_images(folder):
    """Images sitting loose in the folder (or its non-cheatsheet subfolders)."""
    return sorted(p for p in folder.rglob("*")
                  if p.suffix.lower() in IMG_EXT and "cheatsheets" not in p.relative_to(folder).parts)


def due_date(r):
    if not r["last_revised"]:
        return date.min
    return date.fromisoformat(r["last_revised"]) + timedelta(days=INTERVALS[min(r["level"], len(INTERVALS) - 1)])


def mark_revised(r, remembered: bool):
    today = date.today().isoformat()
    r["level"] = r["level"] + 1 if remembered else 0
    r["last_revised"] = today
    r["history"].append({"date": today, "ok": remembered})
    save_data()


def move_image(src, dest_dir):
    if src.exists():
        dest_dir.mkdir(parents=True, exist_ok=True)
        shutil.move(str(src), dest_dir / src.name)


def go_to(folder, num=None):
    st.session_state.page = "Browse"
    st.session_state.folder = folder.name
    if num is not None:
        st.session_state[f"topic_{folder.name}"] = num


def sync_tracker(folder):
    import openpyxl
    tp = folder / "Tracker.xlsx"
    wb = openpyxl.load_workbook(tp)
    ws = wb.active
    for row in ws.iter_rows(min_row=11):
        num = row[0].value
        if isinstance(num, int):
            row[3].value = rec(folder, num)["status"]
    wb.save(tp)
    tracker_statuses.clear()


# ---------- UI pieces ----------

def render_images(folder, num, editable=True):
    imgs = topic_images(folder, num)
    if not imgs:
        st.caption("No cheatsheet images yet.")
        return
    cols = st.columns(2 if len(imgs) > 1 else 1)
    for i, p in enumerate(imgs):
        with cols[i % len(cols)]:
            st.image(str(p), caption=p.name, use_column_width=True)
            if editable:
                st.button("🗑 Remove", key=f"del_{p}", on_click=lambda p=p: p.unlink(missing_ok=True))


def topic_view(folder, t):
    r = rec(folder, t["num"])
    st.subheader(f"{t['num']}. {t['title']}")
    st.caption(f"{folder_label(folder)} › {t['section']}")

    c1, c2, c3 = st.columns([2, 2, 3])
    new_status = c1.selectbox("Status", STATUSES, index=STATUSES.index(r["status"]), key=f"st_{key(folder, t['num'])}")
    if new_status != r["status"]:
        r["status"] = new_status
        save_data()
    c2.metric("Revision level", r["level"], help=f"Next review interval: {INTERVALS[min(r['level'], len(INTERVALS)-1)]} days")
    nxt = due_date(r)
    c3.metric("Next review", "Now" if nxt <= date.today() else nxt.strftime("%a %d %b"),
              help=f"Last revised: {r['last_revised'] or 'never'}")

    tab_cs, tab_story, tab_prompt = st.tabs(["🖼 Cheatsheet", "🧑‍💼 My Experience Story", "🤖 Study Prompt"])

    with tab_cs:
        up = st.file_uploader("Upload cheatsheet images", type=[e[1:] for e in IMG_EXT],
                              accept_multiple_files=True, key=f"up_{key(folder, t['num'])}_{st.session_state.get('upn', 0)}")
        if up:
            d = img_dir(folder, t["num"])
            d.mkdir(parents=True, exist_ok=True)
            for f in up:
                (d / f.name).write_bytes(f.getbuffer())
            st.session_state.upn = st.session_state.get("upn", 0) + 1  # reset uploader
            st.rerun()

        loose = unassigned_images(folder)
        if loose:
            with st.expander(f"📎 Attach an existing image from this folder ({len(loose)} unassigned)"):
                rel = st.selectbox("Image", [str(p.relative_to(folder)) for p in loose],
                                   key=f"pick_{key(folder, t['num'])}")
                pick = folder / rel
                st.image(str(pick), width=300)
                st.button("Move into this topic", key=f"mv_{key(folder, t['num'])}",
                          on_click=move_image, args=(pick, img_dir(folder, t["num"])))

        render_images(folder, t["num"])
        notes = st.text_area("Quick notes (markdown) — formulas, key points, gotchas",
                             r["notes"], height=180, key=f"notes_{key(folder, t['num'])}")
        if notes != r["notes"]:
            r["notes"] = notes
            save_data()
            st.toast("Notes saved")

    with tab_story:
        st.caption("How this topic shows up in your own work. Use real numbers — this is what you'll say in the interview.")
        if not r["story"]:
            st.button("Insert STAR template", key=f"tpl_{key(folder, t['num'])}",
                      on_click=lambda: (r.update(story=STORY_TEMPLATE), save_data()))
        story = st.text_area("Story (markdown)", r["story"], height=320, key=f"story_{key(folder, t['num'])}")
        if story != r["story"]:
            r["story"] = story
            save_data()
            st.toast("Story saved")
        if r["story"].strip():
            with st.expander("Preview", expanded=False):
                st.markdown(r["story"])

    with tab_prompt:
        st.caption("Copy with the button in the top-right of the box.")
        st.code(t["prompt"].strip() or "(no prompt)", language=None)


# ---------- pages ----------

def page_dashboard():
    st.title("📚 Interview Prep Hub")
    today = date.today()
    total = ready = due = 0
    rows = []
    for f in folders():
        ts = get_topics(f)
        recs = [rec(f, t["num"]) for t in ts]
        n_ready = sum(r["status"] == "Ready" for r in recs)
        n_prog = sum(r["status"] == "In Progress" for r in recs)
        n_due = sum(r["status"] != "Yet to Start" and due_date(r) <= today for r in recs)
        n_imgs = sum(bool(topic_images(f, t["num"])) for t in ts)
        n_story = sum(bool(r["story"].strip()) for r in recs)
        total, ready, due = total + len(ts), ready + n_ready, due + n_due
        rows.append((f, len(ts), n_ready, n_prog, n_due, n_imgs, n_story))

    revised_today = sum(any(h["date"] == today.isoformat() for h in r["history"])
                        for r in st.session_state.data.values())
    c = st.columns(4)
    c[0].metric("Topics ready", f"{ready}/{total}")
    c[1].metric("Overall progress", f"{ready / total:.0%}" if total else "–")
    c[2].metric("Due for revision", due)
    c[3].metric("Revised today", revised_today)
    st.progress(ready / total if total else 0)
    if total and ready == total:
        st.success("✅ I am ready for the interview")

    st.divider()
    for f, n, n_ready, n_prog, n_due, n_imgs, n_story in rows:
        with st.container(border=True):
            a, b = st.columns([3, 2])
            a.markdown(f"**{folder_label(f)}**")
            a.progress(n_ready / n if n else 0, text=f"🟢 {n_ready}  🟡 {n_prog}  🔴 {n - n_ready - n_prog}  of {n}")
            b.caption(f"🖼 {n_imgs} with cheatsheets · 🧑‍💼 {n_story} with stories · ⏰ {n_due} due")
            b.button("Open", key=f"open_{f.name}", on_click=go_to, args=(f,))


def page_browse():
    fs = folders()
    names = [f.name for f in fs]
    idx = names.index(st.session_state.folder) if st.session_state.get("folder") in names else 0
    by_name = {f.name: f for f in fs}
    folder = by_name[st.sidebar.selectbox("Folder", names, index=idx, format_func=lambda n: folder_label(by_name[n]))]
    st.session_state.folder = folder.name

    topics = get_topics(folder)
    q = st.sidebar.text_input("🔎 Filter topics")
    status_filter = st.sidebar.multiselect("Status", STATUSES, default=STATUSES)
    shown = [t for t in topics
             if q.lower() in t["title"].lower() and rec(folder, t["num"])["status"] in status_filter]

    def label(t):
        r = rec(folder, t["num"])
        extras = ("🖼" if topic_images(folder, t["num"]) else "") + ("📝" if r["story"].strip() else "")
        return f"{STATUS_ICON[r['status']]} {t['num']}. {t['title']} {extras}"

    if not shown:
        st.info("No topics match the filter.")
        return
    sel_key = f"topic_{folder.name}"
    current = st.session_state.get(sel_key)
    nums = [t["num"] for t in shown]
    by_num = {t["num"]: t for t in shown}
    t = by_num[st.sidebar.radio("Topics", nums, index=nums.index(current) if current in nums else 0,
                                format_func=lambda n: label(by_num[n]))]
    st.session_state[sel_key] = t["num"]

    if st.sidebar.button("💾 Sync statuses → Tracker.xlsx", help="Writes the Status column of this folder's Tracker.xlsx (close it in Excel first)"):
        try:
            sync_tracker(folder)
            st.sidebar.success("Tracker updated")
        except PermissionError:
            st.sidebar.error("Close Tracker.xlsx in Excel and try again")

    topic_view(folder, t)


def page_revise():
    st.title("🔁 Daily Revision")
    today = date.today()
    fs = folders()
    by_name = {f.name: f for f in fs}
    pick = [by_name[n] for n in st.multiselect("Folders", list(by_name), default=list(by_name),
                                               format_func=lambda n: folder_label(by_name[n]))]
    include_new = st.toggle("Include topics never revised (Yet to Start too)", value=False)

    queue = []
    for f in pick:
        for t in get_topics(f):
            r = rec(f, t["num"])
            if r["status"] == "Yet to Start" and not include_new:
                continue
            if due_date(r) <= today:
                queue.append((due_date(r), f, t))
    queue.sort(key=lambda x: (x[0], x[1].name, x[2]["num"]))

    if not queue:
        st.success("🎉 Nothing due today. Mark topics In Progress / Ready to add them to the revision queue.")
        return

    st.progress(0, text=f"{len(queue)} topic(s) due")
    _, f, t = queue[0]
    r = rec(f, t["num"])
    with st.container(border=True):
        st.caption(f"{folder_label(f)} › {t['section']}  ·  level {r['level']}  ·  last revised {r['last_revised'] or 'never'}")
        st.header(f"{t['num']}. {t['title']}")
        st.markdown("**Recall first:** explain it out loud, then tell your story. Then reveal.")

        reveal_key = f"reveal_{key(f, t['num'])}"
        if not st.session_state.get(reveal_key):
            st.button("👀 Reveal cheatsheet & story", type="primary",
                      on_click=lambda: st.session_state.update({reveal_key: True}))
        else:
            render_images(f, t["num"], editable=False)
            if r["notes"].strip():
                st.markdown("#### Notes")
                st.markdown(r["notes"])
            st.markdown("#### My story")
            st.markdown(r["story"] if r["story"].strip() else "_No story yet — add one in Browse._")

        a, b, c = st.columns(3)
        a.button("✅ Nailed it", use_container_width=True, on_click=mark_revised, args=(r, True))
        b.button("😕 Shaky — see again tomorrow", use_container_width=True, on_click=mark_revised, args=(r, False))
        c.button("✏️ Edit this topic", use_container_width=True, on_click=go_to, args=(f, t["num"]))

    with st.expander(f"Up next ({len(queue) - 1})"):
        for d, f2, t2 in queue[1:]:
            st.write(f"{STATUS_ICON[rec(f2, t2['num'])['status']]} {folder_label(f2)} — {t2['num']}. {t2['title']}")


# ---------- main ----------

if "data" not in st.session_state:
    st.session_state.data = load_data()

PAGES = {"Dashboard": page_dashboard, "Browse": page_browse, "Daily Revision": page_revise}
if "page" not in st.session_state:
    st.session_state.page = "Dashboard"
page = st.sidebar.radio("Go to", list(PAGES), index=list(PAGES).index(st.session_state.page), horizontal=True)
st.session_state.page = page
st.sidebar.divider()
PAGES[page]()
