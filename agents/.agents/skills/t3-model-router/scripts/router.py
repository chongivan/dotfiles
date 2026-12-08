#!/usr/bin/env python3
"""t3-model-router: read usage limits, judge the pace, print what to run a task on."""
import json, os, re, sys, time
from datetime import datetime, timezone
from pathlib import Path

SKILL = Path(__file__).resolve().parent.parent
SETTINGS = SKILL / "settings.json"
CACHES = Path.home() / ".t3" / "caches"
STATE = Path(os.environ.get("XDG_STATE_HOME", Path.home() / ".local" / "state")) / "t3-model-router"
READINGS, SWITCHES = STATE / "readings.jsonl", STATE / "switches.jsonl"
PROVIDERS = {"claude": "claudeAgent.json", "codex": "codex.json"}
EFFORTS = ["low", "medium", "high", "xhigh", "max"]
GATE = STATE / "gate"
DECISIONS = STATE / "decisions.jsonl"
HOOK_CMD = 'python3 -I "$HOME/.agents/skills/t3-model-router/scripts/router.py" hook'
ME = "python3 ~/.agents/skills/t3-model-router/scripts/router.py"
# Tools that never need a routing decision: looking around, asking, and the switch itself.
FREE = {"Read", "Glob", "Grep", "ToolSearch", "Skill", "AskUserQuestion", "TodoWrite", "ListAgents",
        "EnterPlanMode", "ExitPlanMode", "ScheduleWakeup", "TaskStop"}
FREE_MCP = re.compile(r"^mcp__.*__(t3_thread_configure|send_to_user|request_secret|orchestrator_capabilities)$")
HANDOFF_MCP = re.compile(r"^mcp__.*__delegate_task$")
# A Bash call that is this script and nothing else (no pipes, redirects or second command).
ROUTER_CMD = re.compile(r"""^[ \t]*python3[ \t]+(-I[ \t]+)?["']?(~|\$HOME|/Users/[^/\s"']+|/home/[^/\s"']+)["']?"""
                        r"""/\.agents/skills/t3-model-router/scripts/router\.py["']?((?:[ \t]+[\w.:,/"'=+-]+)*)[ \t]*$""")


def ts(s):
    return datetime.fromisoformat(s.replace("Z", "+00:00")).timestamp()


def settings():
    return json.loads(SETTINGS.read_text())


def lines(p):
    if not p.exists():
        return []
    out = []
    for l in p.read_text().splitlines():
        try:
            out.append(json.loads(l))
        except ValueError:
            pass
    return out


def read_limits():
    """One entry per limit window, plus banked resets, from T3's provider caches."""
    now, wins, resets, notes = time.time(), [], {}, []
    for prov, fn in PROVIDERS.items():
        f = CACHES / fn
        if not f.exists():
            notes.append(f"{prov}: no T3 data ({f} missing)")
            continue
        u = json.loads(f.read_text()).get("usageLimits") or {}
        if not u.get("windows"):
            notes.append(f"{prov}: T3 has no limit reading yet")
            continue
        age = (now - ts(u["checkedAt"])) / 60
        for w in u["windows"]:
            if w.get("usedPercent") is None or not w.get("resetsAt"):
                continue
            wins.append({"provider": prov, "id": w["id"], "label": w.get("label", w["id"]),
                         "kind": w.get("kind"), "used": float(w["usedPercent"]),
                         "resets": ts(w["resetsAt"]), "mins": w.get("windowDurationMins"),
                         "age": age})
        rc = u.get("resetCredits") or {}
        if rc.get("availableCount"):
            resets[prov] = {"count": rc["availableCount"],
                            "expires": ts(rc["nextExpiresAt"]) if rc.get("nextExpiresAt") else None}
    return wins, resets, notes


def record(wins):
    STATE.mkdir(parents=True, exist_ok=True)
    now = time.time()
    old = [r for r in lines(READINGS) if now - r["t"] < 8 * 86400]
    for w in wins:
        key = f"{w['provider']}/{w['id']}"
        last = next((r for r in reversed(old) if r["k"] == key), None)
        if last and last["u"] == w["used"] and last["r"] == round(w["resets"]) and now - last["t"] < 1800:
            continue
        old.append({"t": round(now), "k": key, "u": w["used"], "r": round(w["resets"])})
    READINGS.write_text("".join(json.dumps(r) + "\n" for r in old))
    return old


def judge(w, hist, pace):
    """Pace of one window: projected use at reset and a state."""
    now = time.time()
    left_h = max((w["resets"] - now) / 3600, 0)
    total_h = (w["mins"] or 0) / 60
    elapsed_h = max(total_h - left_h, 0)
    session = w["kind"] == "session"
    avg = w["used"] / elapsed_h if total_h and elapsed_h >= total_h * 0.1 else None
    lo, hi = (0.5, 3) if session else (2, 24)
    key = f"{w['provider']}/{w['id']}"
    past = [r for r in hist if r["k"] == key and abs(r["r"] - w["resets"]) < 120
            and lo * 3600 <= now - r["t"] <= hi * 3600]
    recent = None
    if past:
        r0 = past[0]
        recent = max(w["used"] - r0["u"], 0) / ((now - r0["t"]) / 3600)
    rates = [r for r in (avg, recent) if r is not None]
    rate = sum(rates) / len(rates) if rates else None
    proj = w["used"] + rate * left_h if rate is not None else None
    out_h = (100 - w["used"]) / rate if rate else None
    crit_h = pace["critical_hours"] * (0.06 if session else 1)
    if w["used"] >= pace["critical_used"] or (out_h is not None and out_h < min(crit_h, left_h)):
        state = "critical"
    elif proj is not None and proj > pace["save_above"]:
        state = "save"
    elif proj is not None and proj < pace["spare_below"] and left_h <= pace["spare_within_hours"] and not session:
        state = "spare"
    else:
        state = "normal"
    return {**w, "left_h": left_h, "elapsed_pct": 100 * elapsed_h / total_h if total_h else None,
            "proj": proj, "out_h": out_h if (out_h is not None and out_h < left_h) else None,
            "recent": recent, "state": state}


def dur(h):
    return f"{int(h // 24)}d {int(h % 24)}h" if h >= 24 else (f"{h:.0f}h" if h >= 1.5 else f"{h * 60:.0f}m")


def day(t):
    return datetime.fromtimestamp(t).strftime("%-d %b")


def gather():
    s = settings()
    wins, resets, notes = read_limits()
    hist = record(wins)
    js = [judge(w, hist, s["pace"]) for w in wins]
    if any(j["age"] > s["pace"]["stale_minutes"] for j in js):
        notes.append("Some readings are over %d min old; T3 refreshes them when the provider is next used."
                     % s["pace"]["stale_minutes"])
    return s, js, resets, notes


WORD = {"critical": "nearly out", "save": "ahead of pace", "normal": "on pace", "spare": "spare"}


def limits_table(js, resets, notes):
    out = ["| Limit | Used | Week/session gone | Projected at reset | Resets in | Pace |", "|---|---|---|---|---|---|"]
    for j in js:
        proj = "—" if j["proj"] is None else (f"{min(j['proj'], 999):.0f}%" + (f" (out in {dur(j['out_h'])})" if j["out_h"] else ""))
        gone = "—" if j["elapsed_pct"] is None else f"{j['elapsed_pct']:.0f}%"
        out.append(f"| {j['provider'].title()} {j['label']} | {j['used']:.0f}% | {gone} | {proj} | {dur(j['left_h'])} | {WORD[j['state']]} |")
    out.append("")
    for p in PROVIDERS:
        r = resets.get(p)
        out.append(f"Banked resets, {p.title()}: " + (f"{r['count']}" + (f", next expires {day(r['expires'])}" if r["expires"] else "") if r else "none shown"))
    out += [f"Note: {n}" for n in notes]
    return "\n".join(out)


def tasks_table(s):
    m = s["models"]
    out = ["| Task | Runs as | On Claude | On Codex |", "|---|---|---|---|"]
    for k, t in s["tasks"].items():
        on = "keep current" if t["model"] == "keep" else f"{t['model']} {t['effort']}"
        out.append(f"| {t['task']} (`{k}`) | {t['run_as']} | {on} | {t['on_codex']} |")
    out.append("")
    out.append("Model ids: " + ", ".join(f"{k} = `{v}`" for k, v in m.items()))
    return "\n".join(out)


def worst(js, prov, skip_fable=True):
    order = ["spare", "normal", "save", "critical"]
    ws = [j for j in js if j["provider"] == prov and not (skip_fable and "fable" in j["id"])]
    if not ws:
        return "unknown"
    top = max((j["state"] for j in ws), key=order.index)
    # spare limit is a weekly matter: a normal session window does not cancel it
    if top == "normal" and any(j["state"] == "spare" for j in ws if j["kind"] != "session"):
        return "spare"
    return top


def adjust():
    s, js, resets, notes = gather()
    cl, cx = worst(js, "claude"), worst(js, "codex")
    fb = next((j["state"] for j in js if "fable" in j["id"]), "unknown")
    now = time.time()
    act = []
    if fb in ("save", "critical"):
        act.append("Fable weekly is %s: run `judgement` tasks on opus xhigh, not fable." % WORD[fb])
    def shape(prov):
        """Worst non-Fable window of a provider: (projected % at reset, hours until it runs out)."""
        ws = [j for j in js if j["provider"] == prov and "fable" not in j["id"]]
        proj = max((j["proj"] for j in ws if j["proj"] is not None), default=None)
        outs = [j["out_h"] for j in ws if j["out_h"] is not None]
        return proj, (min(outs) if outs else None)

    def slower(other, prov):
        """True when `other` is sinking clearly slower than `prov`."""
        (po, oo), (pp, op) = shape(other), shape(prov)
        if oo is None and op is not None:
            return True
        if oo is not None and op is not None:
            return oo > op * 1.5
        return po is not None and pp is not None and po < pp - s["pace"]["sinking_margin"]

    def desc(prov):
        proj, out = shape(prov)
        return f"{prov} projects to {proj:.0f}%" + (f", out in {dur(out)}" if out else "") if proj is not None else f"{prov} has no projection"

    order = ["spare", "normal", "save", "critical"]
    for prov, st, other, ost in (("claude", cl, "codex", cx), ("codex", cx, "claude", cl)):
        if st == "unknown":
            continue
        if ost == "unknown":
            if st in ("save", "critical"):
                act.append(f"{prov.title()} is {WORD[st]} and there is no reading for {other}: drop one effort level on {prov}, do not move chats, and tell Ivan.")
            if st != "spare":
                continue
        afloat = ost in ("normal", "spare")
        better = afloat or (ost in order and order.index(ost) <= order.index(st) and slower(other, prov))
        both = f"({desc(prov)}; {desc(other)})"
        if st == "save" and prov in resets:
            act.append(f"{prov.title()} is ahead of pace, but {resets[prov]['count']} banked reset is in reserve: keep the task table's effort levels on {prov}. " + (f"Send helpers to {other}, which is in better shape." if better else f"Keep helpers on {prov}; {other} is no better {both}.") + " Mention the pace to Ivan once.")
        elif st == "save":
            if afloat:
                act.append(f"{prov.title()} is ahead of pace: drop every {prov} task one effort level, and send helpers and delegates to {other}, which is on pace.")
            elif better:
                act.append(f"{prov.title()} is ahead of pace and {other} is too, but sinking slower {both}: drop one effort level on both, and send helpers to {other}.")
            else:
                act.append(f"{prov.title()} is ahead of pace and {other} is no better {both}: drop every {prov} task one effort level and keep helpers on {prov}. Tell Ivan both are running hot.")
        if st == "critical":
            if afloat:
                act.append(f"{prov.title()} is nearly out: start new chats on {other}. A long chat on {prov} finishes its current task, then switches to {other} (a trimmed handoff) and says so.")
            elif better:
                act.append(f"{prov.title()} is nearly out and {other} is sinking slower {both}: start new chats on {other} at one effort level down. A long chat on {prov} switches only when {prov} actually runs out. Tell Ivan.")
            elif other in resets and prov not in resets:
                act.append(f"{prov.title()} is nearly out and {other} is no better {both}, but {other} has a banked reset: stay put at the lowest effort that does the job and tell Ivan the reset is his call.")
            else:
                act.append(f"{prov.title()} is nearly out and {other} is no better {both}: do not move chats. Lowest effort that does the job, finish the current task, and tell Ivan.")
            if prov in resets:
                r = resets[prov]
                act.append(f"Tell Ivan he has {r['count']} banked {prov.title()} reset" + (f" (expires {day(r['expires'])})" if r["expires"] else "") + ". Never spend it yourself.")
        if st == "spare":
            act.append(f"{prov.title()} has spare limit that will expire unused: one effort level up is allowed on {prov}" + ("; fast mode is allowed on Claude." if prov == "claude" and s["fast_mode"] == "only-when-spare" else "."))
    for prov, r in resets.items():
        if r["expires"] and (r["expires"] - now) / 86400 <= s["pace"]["remind_reset_days"]:
            act.append(f"Remind Ivan: a banked {prov.title()} reset expires {day(r['expires'])} and is unused.")
        if prov == "codex" and cl in ("save", "critical") and cx != "critical":
            act.append("Codex also has a banked reset in reserve, so shifting work to Codex is low-risk.")
    if not act:
        act.append("Limits are on pace: use the task table as written.")
    return s, js, resets, notes, act, cl, fb


def advise():
    s, js, resets, notes, act, cl, fb = adjust()
    print("## Limits\n" + limits_table(js, resets, notes))
    print("\n## Task table\n" + tasks_table(s))
    print("\n## Adjust for usage now\n" + "\n".join(f"- {a}" for a in act))
    print("\n## Always\n- Never: " + "; ".join(s["never"]) + ".")
    print("- Fast mode: " + ("only when the list above allows it." if s["fast_mode"] == "only-when-spare" else s["fast_mode"] + "."))
    print("- Effort changes are free: apply them. Model changes re-read the whole chat once: only at the start of a task, and in a long chat send the task to a helper on the right model.")
    if s["announce"]:
        print("- When you change this chat's model or effort, say so in one line of your reply with the reason, and run `router.py log add \"<chat>: <from> -> <to>, <reason>\"`.")


def show():
    s = settings()
    print(tasks_table(s))
    print("\nNever: " + "; ".join(s["never"]))
    print(f"Fast mode: {s['fast_mode']} · Tell Ivan on every switch: {'yes' if s['announce'] else 'no'}")
    g = s["gate"]
    print(f"Gate (`gate.on`): {'on' if g['on'] else 'off'} · A chat counts as long above `gate.long_chat_tokens` = {g['long_chat_tokens']:,} tokens")
    print("\n| Pace setting | Value | Meaning |\n|---|---|---|")
    why = {"save_above": "Projected % at reset above this = ahead of pace",
           "spare_below": "Projected % at reset below this, close to the reset = spare",
           "spare_within_hours": "How close to the weekly reset 'spare' can apply",
           "critical_used": "Used % at or above this = nearly out",
           "critical_hours": "Also nearly out if the limit would run out within this many hours",
           "remind_reset_days": "Remind about a banked reset this many days before it expires",
           "stale_minutes": "Flag readings older than this",
           "sinking_margin": "The other provider counts as sinking slower if it projects this many points lower"}
    for k, v in s["pace"].items():
        print(f"| `pace.{k}` | {v} | {why.get(k, '')} |")


def set_(key, value):
    s = settings()
    node, parts = s, key.split(".")
    for p in parts[:-1]:
        if not isinstance(node, dict) or p not in node:
            sys.exit(f"No setting called {key}. Run `router.py show` to see the names.")
        node = node[p]
    leaf = parts[-1]
    if not isinstance(node, dict) or leaf not in node or isinstance(node[leaf], (dict, list)):
        sys.exit(f"No single setting called {key}. Run `router.py show` to see the names.")
    old = node[leaf]
    if isinstance(old, bool):
        if value.lower() not in ("true", "false", "yes", "no", "on", "off"):
            sys.exit(f"{key} takes yes or no.")
        new = value.lower() in ("true", "yes", "on")
    elif isinstance(old, (int, float)):
        try:
            new = float(value) if "." in value else int(value)
        except ValueError:
            sys.exit(f"{key} takes a number.")
    else:
        new = value
        if leaf == "effort" and new not in EFFORTS + ["keep"]:
            sys.exit("Effort is one of: " + ", ".join(EFFORTS) + ".")
        if leaf == "model" and new not in list(s["models"]) + ["keep"]:
            sys.exit("Model is one of: " + ", ".join(s["models"]) + ", keep.")
        if leaf == "run_as" and new not in ("chat", "helper", "delegate"):
            sys.exit("run_as is one of: chat, helper, delegate.")
        if leaf == "fast_mode" and new not in ("never", "only-when-spare"):
            sys.exit("fast_mode is never or only-when-spare.")
    node[leaf] = new
    SETTINGS.write_text(json.dumps(s, indent=2) + "\n")
    print(f"{key}: {old} -> {new}")


def log(args, quiet=False):
    STATE.mkdir(parents=True, exist_ok=True)
    if args and args[0] == "add":
        text = " ".join(args[1:]).strip()
        if not text:
            sys.exit("Say what changed.")
        with SWITCHES.open("a") as f:
            f.write(json.dumps({"t": round(time.time()), "what": text}) + "\n")
        if not quiet:
            print("Logged.")
        return
    rows = lines(SWITCHES)[-(int(args[0]) if args and args[0].isdigit() else 20):]
    if not rows:
        print("No switches logged yet.")
    for r in rows:
        print(f"- {datetime.fromtimestamp(r['t']).strftime('%-d %b %H:%M')} · {r['what']}")


def gate_file(sid):
    return GATE / (re.sub(r"[^\w-]", "", sid or "") + ".json")


def gate_load(sid):
    try:
        return json.loads(gate_file(sid).read_text())
    except (OSError, ValueError):
        return {}


def gate_save(sid, st):
    GATE.mkdir(parents=True, exist_ok=True)
    gate_file(sid).write_text(json.dumps(st))
    for f in GATE.glob("*.json"):
        if time.time() - f.stat().st_mtime > 14 * 86400:
            f.unlink(missing_ok=True)


def chat_now(transcript):
    """Model id and context size (tokens) of the chat's latest main-thread reply."""
    try:
        with open(transcript, "rb") as f:
            f.seek(0, 2)
            f.seek(max(f.tell() - 3_000_000, 0))
            tail = f.read().decode("utf-8", "replace").splitlines()
    except (OSError, TypeError):
        return None, None
    for l in reversed(tail):
        if '"type":"assistant"' not in l and '"type": "assistant"' not in l:
            continue
        try:
            d = json.loads(l)
        except ValueError:
            continue
        m = d.get("message") or {}
        if d.get("type") != "assistant" or d.get("isSidechain") or not str(m.get("model", "")).startswith(("claude", "gpt")):
            continue
        u = m.get("usage") or {}
        return m["model"], sum(u.get(k) or 0 for k in ("input_tokens", "cache_read_input_tokens", "cache_creation_input_tokens"))
    return None, None


def event(sid, pid, what, **more):
    """One line in the decisions log: what the gate decided or did, for `checks`."""
    STATE.mkdir(parents=True, exist_ok=True)
    with DECISIONS.open("a") as f:
        f.write(json.dumps({"t": round(time.time()), "chat": (sid or "")[:8], "msg": (pid or "")[:8], "what": what, **more}) + "\n")


def this_chat():
    """Session id of the chat running this command. Codex gives the shell none: take the chat whose hook saw a router command just now."""
    sid = os.environ.get("CLAUDE_CODE_SESSION_ID")
    if sid or not GATE.exists():
        return sid
    fresh = sorted(((gate_load(f.stem).get("seen_t") or 0, f.stem) for f in GATE.glob("*.json")), reverse=True)
    return fresh[0][1] if fresh and time.time() - fresh[0][0] < 20 else None


def deny(msg):
    print("Model router: " + msg, file=sys.stderr)
    sys.exit(2)


def hook():
    """Claude Code hook (UserPromptSubmit and PreToolUse). Any failure lets the call through."""
    try:
        d = json.load(sys.stdin)
        s = settings()
        codex = "prompt_id" not in d and "turn_id" in d
        if codex and not (STATE / "codex-probe.json").exists():  # one-off: what a Codex hook is given (names only)
            STATE.mkdir(parents=True, exist_ok=True)
            (STATE / "codex-probe.json").write_text(json.dumps({"stdin": sorted(d), "env": sorted(k for k in os.environ if k.startswith(("T3", "CODEX")))}))
        in_t3 = any(k.startswith("T3CODE_") for k in os.environ) if codex else os.environ.get("CLAUDE_CODE_ENTRYPOINT") == "t3-code"
        if not s.get("gate", {}).get("on") or d.get("agent_id") or not in_t3:
            return
        sid, pid, ev = d.get("session_id"), d.get("prompt_id") or d.get("turn_id"), d.get("hook_event_name")
        if not sid or not pid:
            return
        st = gate_load(sid)
        if codex:
            st.update(provider="codex", model=d.get("model"))
        tasks = "|".join(s["tasks"])
        if ev == "UserPromptSubmit":
            st["seen_prompt_hook"] = pid
            gate_save(sid, st)
            last = st.get("verdict") or {}
            if last.get("path") == "long-helper" and st.get("prompt_id") != st.get("reported"):
                st["reported"] = st.get("prompt_id")
                gate_save(sid, st)
                print("Model router check: on the previous message this long chat was told to hand its task to a helper. "
                      + ("A helper on the right model was started: the path works." if st.get("handoff") == st.get("prompt_id")
                         else "No helper on the right model was started: the path FAILED or the task was dropped.")
                      + " Tell Ivan this result in one line.")
            if st.get("hold"):
                print(f"Model router: hold is on for this chat ({st['hold']['why']}). Do not change its model or effort.")
            else:
                print(f"Model router: before any {'tool' if codex else 'tool other than Read, Grep or Glob'}, run `{ME} decide <{tasks}>` as its own Bash call and do what it prints. "
                      "No tools needed, no call needed. If Ivan says in his own words to keep this chat's model, run `hold on <his words>` instead.")
            return
        if ev != "PreToolUse":
            return
        tool, inp = d.get("tool_name", ""), d.get("tool_input") or {}
        if tool == "Bash":
            m = ROUTER_CMD.match(inp.get("command", ""))
            if m:
                st["seen_t"] = time.time()
                if (m.group(3) or "").split()[:1] == ["decide"]:
                    st.update(pending=pid, transcript=d.get("transcript_path"))
                gate_save(sid, st)
                return
        if st.get("hold") or tool in FREE or FREE_MCP.match(tool):
            return
    except SystemExit:
        raise
    except Exception:
        return
    if st.get("prompt_id") != pid:
        deny(f"no routing decision for this message yet. Run `{ME} decide <{tasks}>` as its own Bash call "
             "(nothing else on the line), do what it prints, then retry this call.")
    v = st.get("verdict") or {}
    if v.get("state") == "blocked":
        ok = (tool == "Agent" and inp.get("model") == v.get("alias")) or (v.get("delegate") and HANDOFF_MCP.match(tool))
        if ok:
            st["handoff"] = pid
            gate_save(sid, st)
            event(sid, pid, "handoff")
        else:
            if st.get("refused_for") != pid:
                st["refused_for"] = pid
                gate_save(sid, st)
                event(sid, pid, "refused", tool=tool)
            deny(v.get("say", "this chat is on the wrong model for the task.") + " Work tools stay blocked for this message.")
    if tool == "Agent" and not inp.get("model") and inp.get("subagent_type") != "fork":
        deny("name the helper's model in this Agent call (`model`, and `effort` if the table gives one). "
             f"Web research, lookups and file searches run on {s['tasks']['research']['model']} {s['tasks']['research']['effort']}; "
             "other helpers take the model of their task type.")


def decide(args):
    """Record this message's task type and print the one thing to do about model and effort."""
    s, js, resets, notes, act, cl, fb = adjust()
    task = args[0] if args else ""
    if task not in s["tasks"]:
        sys.exit("Use: router.py decide <" + "|".join(s["tasks"]) + ">\n" + tasks_table(s))
    row, sid = s["tasks"][task], this_chat()
    st = gate_load(sid) if sid else {}
    codex = st.get("provider") == "codex"
    model, ctx = (st.get("model"), None) if codex else chat_now(st.get("transcript"))
    alias, effort = row["model"], row["effort"]
    if codex and row["on_codex"] != "keep":
        alias, effort = row["on_codex"].split()
    if not codex and task == "judgement" and fb in ("save", "critical"):
        alias, effort = "opus", "xhigh"
    if codex:
        pass
    elif alias != "keep" and cl == "save" and "claude" not in resets:
        effort = EFFORTS[max(EFFORTS.index(effort) - 1, 0)]
    if alias == "fable" and EFFORTS.index(effort) > EFFORTS.index("high"):
        effort = "high"
    now_effort = os.environ.get("CLAUDE_EFFORT")
    here = next((k for k, v in s["models"].items() if v == model), model or "unknown model")
    v, out = {"state": "go"}, []
    if st.get("hold"):
        out.append(f"Hold is on ({st['hold']['why']}): stay on {here}, change nothing. Carry on.")
    elif alias == "keep":
        out.append(f"`{task}`: keep {here}. Carry on.")
    elif codex and row["on_codex"] == "keep":
        out.append(f"`{task}`: keep {here}. Carry on.")
    elif codex and row["run_as"] != "chat":
        out.append(f"`{task}`: do it in a helper on {alias} at {effort}, not in this chat.")
    elif codex and s["models"].get(alias) == model:
        out.append(f"`{task}`: this chat is on the right model ({here}). Effort should be {effort}: if it is not, set it with t3_thread_configure, then carry on.")
    elif row["run_as"] == "helper":
        out.append(f"`{task}`: do it in a helper, not in this chat: Agent with model \"{alias}\" and effort \"{effort}\". Keep this chat for the conclusions.")
    elif row["run_as"] == "delegate":
        out.append(f"`{task}`: hand it to {s['models'][alias]} at {effort} with delegate_task.")
    elif model is None or s["models"][alias] == model:
        out.append(f"`{task}`: this chat is on the right model ({here})."
                   + (f" Effort should be {effort}, it is {now_effort}: set it with t3_thread_configure (free), then carry on." if now_effort and now_effort != effort else " Carry on."))
    else:
        long = (ctx or 0) > s["gate"]["long_chat_tokens"]
        if long:
            say = (f"`{task}` runs on {alias} {effort} and this chat is on {here}. The chat is long ({ctx:,} tokens), so do not switch it: "
                   f"hand the task to a helper with Agent, model \"{alias}\", effort \"{effort}\", and report what it did.")
        else:
            say = (f"`{task}` runs on {alias} {effort} and this chat is on {here}. Switch it now: t3_thread_configure with modelSelection "
                   f"{{\"model\": \"{s['models'][alias]}\", \"options\": {{\"effort\": \"{effort}\"}}}}. The switch applies from Ivan's next message, "
                   "so then end this turn: tell him in one line what switched and why, and to send \"go\". "
                   f"Or hand the task to a helper with Agent, model \"{alias}\".")
        v = {"state": "blocked", "alias": alias, "say": say, "path": "long-helper" if long else "switch"}
        out.append(say)
        log(["add", f"{os.environ.get('T3CODE_THREAD_ID', 'chat')[:8]}: {here} -> {alias} {effort} for {task} ({'helper, long chat' if long else 'switch'})"], quiet=True)
    if row["run_as"] == "delegate":
        v["delegate"] = True
    extra = [a for a in act if not a.startswith("Limits are on pace")]
    if extra and not st.get("hold") and st.get("told") != extra:  # say it once per chat, again only when it changes
        out.append("Usage right now:\n" + "\n".join(f"- {a}" for a in extra))
        st["told"] = extra
    v.setdefault("path", "hold" if st.get("hold") else ("helper" if row["run_as"] != "chat" and alias != "keep" else "carry-on"))
    if sid and st.get("pending"):
        st.update(prompt_id=st.pop("pending"), task=task, verdict=v)
        event(sid, st["prompt_id"], "decide", task=task, model=here, tokens=ctx, path=v["path"])
    if sid:
        gate_save(sid, st)
    print("\n".join(out))


def checks():
    """Which routes the gate has taken in real chats, and how the long-chat one turned out."""
    rows = lines(DECISIONS)
    names = {"carry-on": "Right model, carry on", "switch": "Wrong model, short chat: switch and stop",
             "long-helper": "Wrong model, long chat: hand to a helper", "helper": "Task type that always goes to a helper", "hold": "Hold is on"}
    print("| Route | Times taken | Last taken |\n|---|---|---|")
    for k, label in names.items():
        hit = [r for r in rows if r["what"] == "decide" and r.get("path") == k]
        print(f"| {label} | {len(hit)} | " + (datetime.fromtimestamp(hit[-1]["t"]).strftime("%-d %b %H:%M") if hit else "never") + " |")
    longs = [r for r in rows if r["what"] == "decide" and r.get("path") == "long-helper"]
    print("\nLong-chat cases: " + ("none yet. It needs a Claude chat over %s tokens on the wrong model for its task." % f"{settings()['gate']['long_chat_tokens']:,}" if not longs else ""))
    for r in longs:
        same = [e["what"] for e in rows if e["chat"] == r["chat"] and e["msg"] == r["msg"]]
        res = "PASSED: a helper on the right model was started" if "handoff" in same else "FAILED or dropped: no helper on the right model was started"
        print(f"- {datetime.fromtimestamp(r['t']).strftime('%-d %b %H:%M')} · chat {r['chat']} · {r['task']} on {r['model']} at {r.get('tokens') or 0:,} tokens · "
              + ("other tools were refused · " if "refused" in same else "") + res)


def install():
    """Put the two hook entries into Claude's and Codex's settings. Safe to run again."""
    for path, label in ((Path.home() / ".claude" / "settings.json", "Claude"), (Path.home() / ".codex" / "hooks.json", "Codex")):
        if not path.parent.exists():
            print(f"{label}: {path.parent} is missing, skipped.")
            continue
        d = json.loads(path.read_text()) if path.exists() else {}
        hooks, added = d.setdefault("hooks", {}), []
        for ev in ("UserPromptSubmit", "PreToolUse"):
            groups = hooks.setdefault(ev, [])
            if not any(h.get("command") == HOOK_CMD for g in groups for h in g.get("hooks", [])):
                groups.append({"hooks": [{"type": "command", "command": HOOK_CMD, "timeout": 5}]})
                added.append(ev)
        if added:
            path.write_text(json.dumps(d, indent=2) + "\n")
        print(f"{label}: " + (f"added {' and '.join(added)} to {path}." if added else "already installed.")
              + (" Codex skips new hooks until Ivan trusts them: /hooks in Codex, or Settings > Hooks in the desktop app." if label == "Codex" and added else ""))


def hold(args):
    """Keep this chat on its model: the gate lets everything through until `hold off`."""
    sid = this_chat()
    if not sid:
        sys.exit("No chat to hold: this only works in a chat where the gate's hook runs.")
    st = gate_load(sid)
    if args and args[0] in ("on", "off"):
        if args[0] == "on":
            st["hold"] = {"since": round(time.time()), "why": " ".join(args[1:]).strip() or "Ivan asked"}
        else:
            st.pop("hold", None)
        gate_save(sid, st)
        log(["add", f"{os.environ.get('T3CODE_THREAD_ID', 'chat')[:8]}: hold {args[0]}" + (f" ({st['hold']['why']})" if args[0] == "on" else "")], quiet=True)
    h = st.get("hold")
    print(f"Hold is on since {datetime.fromtimestamp(h['since']).strftime('%-d %b %H:%M')}: {h['why']}. The router changes nothing in this chat until `hold off`."
          if h else "Hold is off: the router decides model and effort for each message in this chat.")


def main():
    a = sys.argv[1:]
    cmd = a[0] if a else "advise"
    if cmd == "advise":
        advise()
    elif cmd == "limits":
        _, js, resets, notes = gather()
        print(limits_table(js, resets, notes))
    elif cmd == "show":
        show()
    elif cmd == "set" and len(a) >= 3:
        set_(a[1], " ".join(a[2:]))
    elif cmd == "log":
        log(a[1:])
    elif cmd == "decide":
        decide(a[1:])
    elif cmd == "hold":
        hold(a[1:])
    elif cmd == "hook":
        hook()
    elif cmd == "checks":
        checks()
    elif cmd == "install":
        install()
    else:
        sys.exit("Use: router.py advise | decide <task> | hold [on <why>|off] | checks | install | limits | show | set <key> <value> | log [n] | log add <text>")


if __name__ == "__main__":
    main()
