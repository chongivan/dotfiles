#!/usr/bin/env python3
"""Fixed work for t3-citation-highlight: show, set and restore the citation flash.

The theme file T3 reads is ~/.t3/userdata/themes/t3-chat-bright-highlight.json.
assets/settings.json holds the flash settings; assets/theme.json is the backup of the whole theme.
Every change rewrites the theme's css from settings.json and refreshes the backup.
After any change the agent must reapply the theme with t3_theme_set (see SKILL.md).
"""
import argparse, json, re, shutil, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent.parent
SETTINGS = HERE / "assets" / "settings.json"
BACKUP = HERE / "assets" / "theme.json"
THEME_ID = "t3-chat-bright-highlight"
LIVE = Path.home() / ".t3" / "userdata" / "themes" / f"{THEME_ID}.json"
DURATION = 3.0  # the app removes the highlight at 3 s; a theme cannot extend it


def load(p):
    return json.loads(p.read_text())


def save(p, data):
    p.write_text(json.dumps(data, indent=2) + "\n")


def css(s):
    c, k = s["color"], s["strength"]
    stops = " ".join(f"{round(t / DURATION * 100, 2):g}% {{ --t3cb-flash: {v:g}; }}" for t, v in s["keyframes"])
    return (
        "@property --t3cb-flash { syntax: '<number>'; inherits: true; initial-value: 0; }\n"
        f"@keyframes t3cb-flash {{ {stops} }}\n"
        f"[data-citation-highlighted=\"true\"] {{ animation: t3cb-flash {DURATION:g}s ease-in-out forwards; }}\n"
        f"::highlight(t3-assistant-citation) {{ background-color: color-mix(in oklab, {c} calc(var(--t3cb-flash) * {k:g}%), transparent) !important; }}\n"
        f"::highlight(t3-assistant-citation-comment) {{ background-color: {c} !important; }}"
    )


def write(s):
    if not LIVE.exists():
        sys.exit(f"No theme file at {LIVE}. Run: tch.py restore")
    theme = load(LIVE)
    theme["css"] = css(s)
    save(LIVE, theme)
    save(SETTINGS, s)
    shutil.copyfile(LIVE, BACKUP)


def show(s):
    print(f"Theme file: {LIVE}" + ("" if LIVE.exists() else "  (MISSING, run restore)"))
    print(f"Color: {s['color']}   Peak strength: {s['strength']:g}%   Length: {DURATION:g} s (fixed by the app)")
    print("\n| Time (s) | Strength |\n|---|---|")
    for t, v in s["keyframes"]:
        print(f"| {t:g} | {v * s['strength']:g}% |")
    if LIVE.exists() and load(LIVE).get("css") != css(s):
        print("\nWarning: the theme file's css differs from settings.json (edited by hand or by the app).")


def parse_frames(text):
    frames = []
    for part in text.split(","):
        t, v = part.split(":")
        t, v = float(t), float(v)
        if not (0 <= t <= DURATION and 0 <= v <= 1):
            sys.exit(f"Bad keyframe {part!r}: time 0..{DURATION:g}, strength 0..1")
        frames.append([t, v])
    frames.sort()
    if frames[0][0] != 0 or frames[-1][0] != DURATION:
        sys.exit(f"Keyframes must start at 0 and end at {DURATION:g}")
    return frames


def main():
    ap = argparse.ArgumentParser()
    sub = ap.add_subparsers(dest="cmd", required=True)
    sub.add_parser("show")
    st = sub.add_parser("set")
    st.add_argument("--color")
    st.add_argument("--strength", type=float)
    st.add_argument("--keyframes", help="seconds:strength pairs, e.g. 0:1,0.6:1,0.9:0,...,3:0")
    sub.add_parser("restore")
    a = ap.parse_args()
    s = load(SETTINGS)
    if a.cmd == "show":
        show(s)
    elif a.cmd == "set":
        if a.color:
            if not re.fullmatch(r"#[0-9a-fA-F]{6}", a.color):
                sys.exit("Color must be a hex code like #7a5a1e")
            s["color"] = a.color.lower()
        if a.strength is not None:
            if not 0 < a.strength <= 100:
                sys.exit("Strength must be 1 to 100")
            s["strength"] = a.strength
        if a.keyframes:
            s["keyframes"] = parse_frames(a.keyframes)
        write(s)
        show(s)
    elif a.cmd == "restore":
        LIVE.parent.mkdir(parents=True, exist_ok=True)
        if LIVE.exists():
            shutil.copyfile(LIVE, LIVE.with_suffix(".json.bak"))
        shutil.copyfile(BACKUP, LIVE)
        write(s)
        print(f"Restored {LIVE} from the backup.")
        show(s)


if __name__ == "__main__":
    main()
