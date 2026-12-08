#!/usr/bin/env python3
"""skill-god: the fixed work behind the skill. Python 3, no installs.

  sg.py help                         skill-god's own command table
  sg.py ls                           the library, numbered, each skill with its commands
  sg.py use <number|name>            which skill that is, and the SKILL.md to read
  sg.py table [skill]                a skill's command table (from its commands.json)
  sg.py add <skill> --what "..."     put a skill in the library
  sg.py remove <number|name>         take a skill out of the library (the skill itself stays)
  sg.py new <name> --what "..."      lay out a new skill with commands (--hidden, --project DIR)
  sg.py selfcheck [skill] [--check]  write a skill's command table into its SKILL.md and check it
  sg.py link [--project DIR]         link skills so Claude Code and Codex see them
  sg.py sync                         check every skill, the links and what is not on GitHub; changes nothing, lists options
  sg.py save [skill ...]             an option of sync: look for secrets, commit those skills (or all), push
  sg.py autosave <skill ...> --mine <file ...>   save what this chat changed, only if every check passes

"global-rules" is the name for the two global rules files (RULES below); save and autosave take it like a skill name.
"dotfiles" is the name for every other file in the repository (not a skill, not the archive, not RULES).
"""
import argparse, json, os, re, subprocess, sys
from pathlib import Path

SKILL = Path(__file__).resolve().parents[1]
SKILLS = SKILL.parent                      # ~/.dotfiles/agents/.agents/skills
HOME = Path.home()
LIB = SKILL / 'library.json'
START, END = '<!-- commands:start -->', '<!-- commands:end -->'
QUIET = ('help', 'selfcheck')              # every skill has these; the short list leaves them out
ABOUT = ("The library: the skills 'sg.py help' lists, in this order (the order gives the numbers). "
         "Change it with 'sg.py add' and 'sg.py remove'.")


def die(msg):
    print(msg, file=sys.stderr); sys.exit(1)


RULES = ('claude/.claude/CLAUDE.md', 'codex/.codex/AGENTS.md')   # the global rules files, from the repository root
RULES_NAME = 'global-rules'
DOTFILES_NAME = 'dotfiles'                 # every other file in the repository
RESERVED = (RULES_NAME, DOTFILES_NAME)
BADGE = '.github/skills.json'              # rewritten and staged by the commit hook; never a change of its own


def run(*cmd, cwd=None, env=None):
    return subprocess.run([str(c) for c in cmd], cwd=cwd, capture_output=True, text=True,
                          env={**os.environ, **env} if env else None)


def repo():
    r = run('git', 'rev-parse', '--show-toplevel', cwd=SKILLS)
    return Path(r.stdout.strip()) if r.returncode == 0 else None


# ---------- the library ----------

def library():
    return json.loads(LIB.read_text())['skills'] if LIB.exists() else []


def save_library(items):
    LIB.write_text(json.dumps({'about': ABOUT, 'skills': items}, indent=2, ensure_ascii=False) + '\n')


def find(name):
    """The folder of a skill: the shared ones first, then the project around the current folder."""
    if (SKILLS / name / 'SKILL.md').exists(): return SKILLS / name
    here = Path.cwd()
    for d in (here, *here.parents):
        if (d / '.agents' / 'skills' / name / 'SKILL.md').exists(): return d / '.agents' / 'skills' / name
    return None


def folder(entry):
    if entry.get('path'):
        p = Path(entry['path'])
        return p if (p / 'SKILL.md').exists() else None
    return find(entry['name'])


def resolve(word):
    lib = library()
    if word.isdigit():
        if 1 <= int(word) <= len(lib): return lib[int(word) - 1]
        die(f'There is no number {word}: the library has {len(lib)} skill(s).')
    w = word.lower().lstrip('/$')
    hit = [e for e in lib if e['name'] == w] or [e for e in lib if w in e['name']]
    if len(hit) == 1: return hit[0]
    if not hit: die(f'No skill in the library matches "{word}". The library: ' + (', '.join(e['name'] for e in lib) or 'empty') + '.')
    die(f'"{word}" matches more than one: ' + ', '.join(e['name'] for e in hit) + '.')


# ---------- commands.json, tables ----------

def commands(d):
    f = d / 'commands.json'
    return json.loads(f.read_text())['commands'] if f.exists() else None


def table(cs):
    rows = ['| Command | Short | What it does |', '|---|---|---|']
    for c in cs:
        name = c['name'] + (' ' + c['args'] if c.get('args') else '')
        rows.append(f"| `{name}` | `{c['short']}` | {c['what']} |")
    return '\n'.join(rows)


def short_line(cs):
    bits = []
    for c in cs:
        if c['name'] in QUIET: continue
        bits.append(f"`{c['short']}` {c['name']}" + (f": {c['gist']}" if c.get('gist') else ''))
    return ' · '.join(bits)


def cmd_help(a):
    print(table(commands(SKILL)))


def cmd_ls(a):
    lib = library()
    if not lib: print('The library is empty. Put a skill in with `add`, or make one with `create`.'); return
    for i, e in enumerate(lib, 1):
        d = folder(e)
        cs = commands(d) if d else None
        line = short_line(cs) if cs else ''
        print(f"**{i} · {e['name']}**: {e['what']}" + ('  ' if line or not d else ''))   # two spaces = line break
        if not d: print('(its folder is missing; `remove` it or put it back)')
        elif line: print(line)
        print()
    print('To use one: its number or name, then what you want.')


def cmd_table(a):
    d = find(a.skill) if a.skill else SKILL
    if not d: die(f'There is no skill called {a.skill}.')
    cs = commands(d)
    if cs is None: die(f'{d.name} has no commands.json.')
    print(table(cs))


def cmd_use(a):
    e = resolve(a.which)
    d = folder(e)
    if not d: die(f"{e['name']} is in the library but its folder is missing.")
    print(e['name']); print(d / 'SKILL.md')


# ---------- add, remove ----------

def front(d):
    text = (d / 'SKILL.md').read_text()
    m = re.search(r'^---\n(.*?)\n---\n', text, re.S)
    return text, (m.group(1) if m else '')


def cmd_add(a):
    name = a.skill.lower().lstrip('/$')
    d = find(name)
    if not d: die(f'There is no skill called {name} (looked in {SKILLS} and in this project).')
    lib = library()
    if any(e['name'] == name for e in lib): die(f'{name} is already in the library.')
    what = (a.what or '').strip()
    if not what:
        m = re.search(r"^description:\s*'?(.*?)'?\s*$", front(d)[1], re.M)
        what = re.split(r'(?<=[.!?])\s', m.group(1))[0] if m else ''
    if not what: die('Say what the skill is in a few words: --what "..."')
    if len(what) > 90: die(f'--what is {len(what)} characters; keep it under 90 so the list stays short.')
    entry = {'name': name, 'what': what}
    if SKILLS not in d.parents: entry['path'] = str(d)
    lib.append(entry); save_library(lib)
    print(f'Added {name} as number {len(lib)}.' + ('' if commands(d) else ' It has no commands.json, so the list shows it without commands.'))


def cmd_remove(a):
    e = resolve(a.which)
    save_library([x for x in library() if x['name'] != e['name']])
    print(f"Took {e['name']} out of the library. The skill itself is untouched.")


# ---------- new ----------

SKILL_MD = """---
name: {name}
description: '{desc}'
{hidden}---

# {name}

{what}

**If you change any file in this skill, run `python3 ~/.agents/skills/skill-god/scripts/sg.py selfcheck {name}` before you finish.** Commands are added, renamed or removed only in `commands.json`; selfcheck writes the table below from it.

## Commands

{start}
{end}

How to read a request:

- Nothing after the skill name, or `help` / `h`: reply with the command table above, copied exactly, and nothing else. No tool call, no extra words.
- First word is a command or its short form: do that command.
- Anything else: TODO name the command that is the default, or say to work out which one was meant.

TODO one short section per command that you carry out yourself (a command a script does needs only its line in the table).

## Gotchas

- TODO what goes wrong, one line each. Delete this section if there is nothing.
"""

SELFCHECK_SH = """#!/bin/sh
# Run by ~/.dotfiles/bin/skills-selfcheck (the dotfiles pre-commit hook). Fails if the skill is out of step.
sg="$HOME/.agents/skills/skill-god/scripts/sg.py"
[ -f "$sg" ] || exit 0
exec python3 "$sg" selfcheck {name} --check
"""


def cmd_new(a):
    name = a.name.lower()
    if not re.fullmatch(r'[a-z0-9]+(-[a-z0-9]+)*', name): die('A skill name is lowercase letters, digits and hyphens.')
    if name in RESERVED: die(f'{name} is taken: it is a save name (global-rules: the global rules files; dotfiles: every other repository file).')
    what = a.what.strip().rstrip('.') + '.'
    if "'" in what: die("No apostrophes in --what (it goes inside a single-quoted line); use ’ or reword.")
    base = (Path(a.project).resolve() / '.agents' / 'skills') if a.project else SKILLS
    d = base / name
    if d.exists() or find(name): die(f'A skill called {name} already exists.')
    (d / 'scripts').mkdir(parents=True); (d / 'agents').mkdir()
    desc = f'{what} Invoked as /{name} or ${name} with a command: help (h).'
    (d / 'SKILL.md').write_text(SKILL_MD.format(name=name, desc=desc, what=what, start=START, end=END,
                                                hidden='disable-model-invocation: true\n' if a.hidden else ''))
    cs = [{'name': 'help', 'short': 'h', 'args': '', 'what': 'Show this list of commands.', 'gist': '', 'how': 'table'},
          {'name': 'selfcheck', 'short': 'sc', 'args': '', 'what': 'For agents changing this skill: rewrite the command table in SKILL.md and check nothing is out of step.', 'gist': '', 'how': 'script:selfcheck'}]
    about = f"The only list of {name} commands. selfcheck writes it into SKILL.md. Change commands here, never in SKILL.md."
    (d / 'commands.json').write_text(json.dumps({'about': about, 'commands': cs}, indent=2, ensure_ascii=False) + '\n')
    sc = d / 'scripts' / 'selfcheck'
    sc.write_text(SELFCHECK_SH.format(name=name)); sc.chmod(0o755)
    title = name.replace('-', ' ').capitalize()
    (d / 'agents' / 'openai.yaml').write_text(
        f'interface:\n  display_name: "{title}"\n  short_description: "{what[:60].rstrip(".")}"\n  default_prompt: "Use ${name} help to see its commands."\n'
        f'policy:\n  allow_implicit_invocation: {"false" if a.hidden else "true"}\n')
    print(f'Laid out {d}')
    print('Next: add its commands to commands.json, fill every TODO in SKILL.md, then run: sg.py selfcheck ' + name)


# ---------- selfcheck ----------

def check_skill(d, check):
    """Problems with one skill, as a list of lines. Writes the command table unless check is set."""
    bad, notes = [], []
    md = d / 'SKILL.md'
    text, fm = front(d)
    name = re.search(r'^name:\s*(\S+)', fm, re.M)
    desc = re.search(r"^description:\s*'(.*)'\s*$", fm, re.M)
    if not name or name.group(1) != d.name: bad.append('the name in SKILL.md must match the folder name ' + d.name)
    if not desc: bad.append('SKILL.md needs a single-quoted description on one line')
    elif len(desc.group(1)) > 1024: bad.append('the description is over 1,024 characters')
    elif len(desc.group(1)) > 400: notes.append(f'the description is {len(desc.group(1))} characters; agents read it in every chat, so shorter is cheaper')
    if text.count('\n') > 500: bad.append('SKILL.md is over 500 lines; move detail into references/')
    if re.search(r'\bTODO\b', text): bad.append('SKILL.md still has a TODO')
    for ref in sorted(set(re.findall(r'`((?:references|scripts|assets)/[\w./-]+)`', text))):
        if not (d / ref).exists(): bad.append('SKILL.md names a missing file: ' + ref)
    try:
        cs = commands(d)
    except Exception as e:
        return bad + ['commands.json does not read: ' + str(e)], notes, 0
    if cs is None: return bad, notes, 0
    words = [w for c in cs for k in ('name', 'short') for w in str(c.get(k, '')).split('/') if w]
    for w in sorted(set(w for w in words if words.count(w) > 1)): bad.append(f'"{w}" is used by two commands in commands.json')
    if 'help' not in words or 'h' not in words: bad.append('commands.json needs a help command with the short form h')
    for c in cs:
        for k in ('name', 'short', 'what', 'how'):
            if not c.get(k): bad.append(f"command {c.get('name')} has no \"{k}\"")
        how = c.get('how', '')
        if how.startswith('script:') and not any((d / 'scripts').glob('*')): bad.append(f"command {c['name']} says a script does it, but scripts/ is empty")
        if how.startswith('read:') and not (d / how[5:]).exists(): bad.append(f"command {c['name']} points at a missing file: {how}")
        if len(c.get('gist', '')) > 40: bad.append(f"command {c['name']}: the gist is over 40 characters")
    if START not in text or END not in text: bad.append('SKILL.md has lost its command table markers')
    else:
        new = text[:text.index(START) + len(START)] + '\n' + table(cs) + '\n' + text[text.index(END):]
        if new != text:
            if check: bad.append(f'the command table in SKILL.md is out of date; run: sg.py selfcheck {d.name}')
            else: md.write_text(new); print('Rewrote the command table in SKILL.md from commands.json.')
    return bad, notes, len(cs)


def cmd_selfcheck(a):
    d = find(a.skill) if a.skill else SKILL
    if not d: die(f'There is no skill called {a.skill}.')
    bad, notes, n = check_skill(d, a.check)
    if d == SKILL:
        for e in library():
            if not folder(e): bad.append(f"library.json lists {e['name']}, which does not exist")
    for b in bad: print('FAIL: ' + b)
    for x in notes: print('note: ' + x)
    print(f'selfcheck {d.name}: ' + ('FAILED' if bad else 'ok') + f' ({n} commands)')
    sys.exit(1 if bad else 0)


# ---------- link, doctor, sync ----------

def do_link(project=None):
    root, out = repo(), []
    if root is None: die(f'{SKILLS} is not inside a git repository.')
    r = run('stow', '-R', 'agents', cwd=root)
    if r.returncode: die('stow failed:\n' + r.stdout + r.stderr)
    cmd = [root / 'bin' / 'agents-sync'] + (['--project', project] if project else ['--global'])
    r = run(*cmd)
    if r.returncode: die('agents-sync failed:\n' + r.stdout + r.stderr)
    return [l for l in r.stdout.splitlines() if l and not l.startswith('#')]


def cmd_link(a):
    changed = do_link(a.project)
    print('\n'.join(changed) if changed else 'Every skill is already linked.')


def links_ok(name, d):
    return all(p.exists() and p.resolve() == d.resolve() for p in (HOME / '.agents' / 'skills' / name, HOME / '.claude' / 'skills' / name))


ARCHIVE = Path('.skill-archive')


def cmd_archived(a):
    entries = sorted(p.parent.name for p in (repo() / ARCHIVE).glob('*/SKILL.md.archived'))
    print('\n'.join(entries) or 'No archived skills.')


def move_skill(name, restoring):
    if not re.fullmatch(r'[a-z0-9]+(?:-[a-z0-9]+)*', name) or name == SKILL.name:
        die('Choose the exact name of a shared skill other than skill-god.')
    active = SKILLS / name
    dormant = repo() / ARCHIVE / name
    source, dest = (dormant, active) if restoring else (active, dormant)
    old, new = ('SKILL.md.archived', 'SKILL.md') if restoring else ('SKILL.md', 'SKILL.md.archived')
    if source.is_symlink() or not (source / old).is_file():
        die(f'Missing {source / old}.')
    if os.path.lexists(dest) or os.path.lexists(source / new):
        die(f'A destination already exists for {name}.')
    links = []
    for base in (HOME / '.claude/skills', HOME / '.codex/skills', HOME / '.agents/skills'):
        link = base / name
        if link.parent.resolve() == SKILLS or not os.path.lexists(link):
            continue
        if not link.is_symlink() or link.resolve() != active:
            die(f'Conflicting installation at {link}.')
        links.append((link, os.readlink(link)))
    members = library()
    record = source / '.skill-god-library.json'
    if not restoring and os.path.lexists(record):
        die(f'Reserved archive metadata already exists at {record}.')
    entry = next((e for e in members if e['name'] == name and folder(e) == active), None)
    saved = json.loads(record.read_text()) if restoring and record.exists() else None
    if saved and any(e['name'] == name for e in members):
        die(f'The library already contains {name}.')
    dest.parent.mkdir(exist_ok=True)
    source.rename(dest)
    try:
        (dest / old).rename(dest / new)
        if restoring:
            do_link()
            if not links_ok(name, active):
                die(f'Could not link {name} for both agents.')
            if saved:
                updated = members.copy()
                updated.insert(saved['index'], saved['entry'])
                save_library(updated)
                (dest / record.name).unlink()
        else:
            for link, _ in links:
                link.unlink()
            if entry:
                (dest / record.name).write_text(json.dumps({'index': members.index(entry), 'entry': entry}) + '\n')
                save_library([e for e in members if e != entry])
    except BaseException:
        if (dest / new).exists():
            (dest / new).rename(dest / old)
        if entry and not restoring:
            (dest / record.name).unlink(missing_ok=True)
        dest.rename(source)
        if restoring:
            for base in (HOME / '.claude/skills', HOME / '.agents/skills'):
                link = base / name
                if link.is_symlink() and link.resolve() == active:
                    link.unlink()
        for link, target in links:
            if not os.path.lexists(link):
                link.symlink_to(target)
        raise
    print(('Restored ' if restoring else 'Archived ') + name)


def cmd_archive(a):
    move_skill(a.skill, False)


def cmd_restore(a):
    move_skill(a.skill, True)


def changed_skill(path, rel):
    """The save name of a changed file: its skill, global-rules or dotfiles."""
    if str(path) in RULES: return RULES_NAME
    path = Path(path)
    if path.parts[0] == str(ARCHIVE): return path.relative_to(ARCHIVE).parts[0]
    if rel in path.parents: return path.relative_to(rel).parts[0]
    return DOTFILES_NAME


def save_path(p, rel):
    """What to hand git for a changed file: the file itself, or the whole folder of its skill."""
    if changed_skill(p, rel) in RESERVED: return Path(p)
    return (ARCHIVE if Path(p).parts[0] == str(ARCHIVE) else rel) / changed_skill(p, rel)


def changed_files():
    """Changed or new files in the repository (all but the badge), as paths from the repository root; deleted ones apart."""
    root = repo()
    rel = SKILLS.relative_to(root)
    r = run('git', 'status', '--porcelain=v1', '--no-renames', '-z', '--untracked-files=all', '--', '.', f':(exclude){BADGE}', cwd=root)
    live, gone, parts, i = [], [], r.stdout.split('\0'), 0
    while i < len(parts):
        p = parts[i]; i += 1
        if not p: continue
        code, path = p[:2], p[3:]
        if code[0] in 'RC': i += 1                      # the old name of a rename follows
        if '__pycache__' in path or path.endswith(('.pyc', '.DS_Store')): continue
        (gone if 'D' in code and not (root / path).exists() else live).append(path)
    return root, rel, live, gone


def doctor():
    """Returns (lines, failed)."""
    lines, failed = [], False
    for i, e in enumerate(library(), 1):
        d = folder(e)
        if not d:
            lines.append(f"FAIL {i} {e['name']}: its folder is missing"); failed = True; continue
        bad, notes, n = check_skill(d, True)
        if SKILLS in d.parents and not links_ok(e['name'], d): bad.append('not linked for Claude Code and Codex; run: sg.py link')
        own = d / 'scripts' / 'selfcheck'
        if own.exists() and 'sg.py' not in own.read_text():
            r = run(own)
            if r.returncode: bad.append('its own check failed: ' + ' / '.join((r.stdout + r.stderr).strip().splitlines()[-3:]))
        if bad: failed = True
        lines.append(('FAIL ' if bad else 'ok   ') + f"{i} {e['name']}" + (f' ({n} commands)' if n else ' (no commands)'))
        lines += ['       ' + b for b in bad] + ['       note: ' + x for x in notes]
    bad, notes, n = check_skill(SKILL, True)
    if not links_ok(SKILL.name, SKILL): bad.append('not linked for Claude Code and Codex; run: sg.py link')
    if bad: failed = True
    lines.append(('FAIL ' if bad else 'ok   ') + f'skill-god itself ({n} commands)'); lines += ['       ' + b for b in bad]
    listed = {e['name'] for e in library()} | {SKILL.name}
    spare = sorted(p.parent.name for p in SKILLS.glob('*/commands.json') if p.parent.name not in listed)
    if spare: lines.append('note: has commands but is not in the library: ' + ', '.join(spare))
    return lines, failed


def unsaved():
    root, rel, live, gone = changed_files()
    names = sorted({changed_skill(p, rel) for p in live + gone})
    return root, rel, live, gone, names


def unlinked():
    return sorted(p.parent.name for p in SKILLS.glob('*/SKILL.md') if not links_ok(p.parent.name, p.parent))


def github_inventory(root, rel):
    branch = run('git', 'branch', '--show-current', cwd=root).stdout.strip()
    remote = run('git', 'config', '--get', f'branch.{branch}.remote', cwd=root).stdout.strip()
    ref = run('git', 'config', '--get', f'branch.{branch}.merge', cwd=root).stdout.strip()
    if not ref or remote in ('', '.'):
        raise ValueError('GitHub status unknown. This branch has no remote upstream.')
    fetch = run('git', 'fetch', '--no-tags', remote, ref, cwd=root)
    if fetch.returncode:
        raise ValueError('Could not fetch the upstream branch. ' + fetch.stderr.strip())
    revision = run('git', 'rev-parse', 'FETCH_HEAD', cwd=root).stdout.strip()
    groups = []
    for base, manifest in ((rel, 'SKILL.md'), (ARCHIVE, 'SKILL.md.archived')):
        tree = run('git', 'ls-tree', '-r', '-z', '--name-only', revision, '--', base, cwd=root)
        diff = run('git', 'diff', '--no-renames', '--name-only', '-z', revision, '--', base, cwd=root)
        extra = run('git', 'ls-files', '--others', '--exclude-standard', '-z', '--', base, cwd=root)
        for result in (tree, diff, extra):
            if result.returncode:
                raise ValueError('GitHub comparison failed. ' + result.stderr.strip())
        paths = [Path(p).relative_to(base) for p in tree.stdout.split('\0') if p]
        published = {p.parts[0] for p in paths if len(p.parts) == 2 and p.name == manifest}
        local = {p.parent.name for p in (root / base).glob('*/' + manifest) if p.is_file()}
        changed = {Path(p).relative_to(base).parts[0] for out in (diff, extra) for p in out.stdout.split('\0') if p}
        listed = []
        for name in sorted(published):
            note = ''
            if name not in local:
                note = ' (absent locally)'
            elif name in changed:
                note = ' (differs locally)'
            listed.append(name + note)
        groups.extend([listed, sorted(local - published)])
    pending = run('git', 'diff', '--name-only', '--no-renames', '-z', revision + '...HEAD',
                  '--', '.', f':(exclude){BADGE}', cwd=root)
    if pending.returncode:
        raise ValueError('Could not compare local commits. ' + pending.stderr.strip())
    return groups, sorted({changed_skill(p, rel) for p in pending.stdout.split('\0') if p})


def sync_table(groups):
    labels = (
        'Active skills on GitHub', 'Active skills only on this Mac',
        'Archived skills on GitHub', 'Archived skills only on this Mac',
        'Skills with uncommitted changes', 'Skills with committed changes waiting to push',
        'Active skills missing a Codex or Claude link',
    )
    print('| Status | Count | Names |')
    print('|---|---:|---|')
    for label, names in zip(labels, groups):
        if names is None:
            print(f'| {label} | ? | Unknown |')
        else:
            cell = ', '.join(f"`{name}`" for name in names) or '—'
            print(f'| {label} | {len(names)} | {cell} |')


def cmd_sync(a):
    """Checks only. Prints what it found and the options; changes nothing."""
    lines, failed = doctor()
    loose, (root, rel, live, gone, names) = unlinked(), unsaved()
    problem = None
    try:
        inventory, pending = github_inventory(root, rel)
    except ValueError as error:
        inventory, pending, problem = [None] * 4, None, str(error)
    sync_table([*inventory, names, pending, loose])
    print()
    if problem:
        print(problem)
    print('\n'.join(lines))
    rules = root / 'codex/.codex/AGENTS.md'
    installed = HOME / '.codex' / 'AGENTS.md'
    heading = '## Messages received during ongoing work'
    if not rules.is_file() or heading not in rules.read_text().splitlines():
        print('Codex-only mid-turn rule: missing from the global rules file.')
    elif not installed.is_file() or installed.resolve() != rules.resolve():
        print('Codex-only mid-turn rule: global rules file is not linked.')
    elif (installed.parent / 'AGENTS.override.md').is_file() and (installed.parent / 'AGENTS.override.md').stat().st_size:
        print('Codex-only mid-turn rule: check the active AGENTS.override.md.')
    else:
        print('Codex-only mid-turn rule: installed in ~/.codex/AGENTS.md.')
    hits = scan(root, live)
    ahead = run('git', 'rev-list', '--count', '@{u}..HEAD', cwd=root).stdout.strip() or '0'
    print()
    print(f'Not linked for Claude Code and Codex: {", ".join(loose)}' if loose else 'Linked: every skill.')
    if ahead != '0': print(f'Committed on this Mac but not pushed: {ahead} commit(s).')
    for h in hits: print('Looks like a secret or too big: ' + h)
    opts = []
    if failed: opts.append('Fix the FAIL lines above (the agent does it, then runs sync again).')
    if loose: opts.append(f'Link the {len(loose)} unlinked skill(s): sg.py link')
    if hits: opts.append('Look at the lines named above before anything is saved.')
    elif names and not failed:
        if len(names) == 1:
            opts.append(f'Commit and push `{names[0]}` to GitHub.')
        else:
            opts.extend([f'Commit and push all {len(names)} changed skills to GitHub.',
                         'Commit and push selected skills. Reply with their names.'])
    elif ahead != '0' and not failed: opts.append('Push the waiting commit(s): sg.py save')
    print()
    if problem: opts.append('Retry sync to verify GitHub status.')
    if failed or hits or loose or problem:
        result = 'Some checks need attention. See the details above.'
    elif len(names) == 1 and ahead == '0':
        result = f'All checks passed. Only `{names[0]}` has uncommitted changes.'
    elif names or ahead != '0':
        result = 'All checks passed. Changes are waiting to be saved to GitHub.'
    else:
        result = 'All checks passed. Nothing to commit or push.'
    print(result + '\n')
    for i, o in enumerate(opts + ['Do nothing.'], 1): print(f'{i}. {o}')


SECRETS = [
    ('a private key', r'-----BEGIN [A-Z ]*PRIVATE KEY-----'),
    ('an API key (sk-...)', r'\bsk-[A-Za-z0-9_-]{20,}'),
    ('a GitHub token', r'\b(gh[pousr]_[A-Za-z0-9]{30,}|github_pat_[A-Za-z0-9_]{30,})'),
    ('an AWS key', r'\bAKIA[0-9A-Z]{16}\b'),
    ('a Slack token', r'\bxox[abprs]-[A-Za-z0-9-]{10,}'),
    ('a Google key', r'\bAIza[0-9A-Za-z_-]{35}\b'),
    ('a Stripe live key', r'\b[sr]k_live_[0-9A-Za-z]{20,}'),
    ('a Resend key', r'\bre_[A-Za-z0-9]{8,}_[A-Za-z0-9]{16,}'),
    ('a password or token written out', r'(?i)\b(password|passwd|secret|token|api[_-]?key)\b["\']?\s*[:=]\s*["\']?[A-Za-z0-9/+_-]{24,}'),
]


def scan(root, files):
    hits = []
    for p in files:
        f = root / p
        try:
            if f.stat().st_size > 5_000_000: hits.append(f'{p}: the file is over 5 MB'); continue
            text = f.read_text()
        except (UnicodeDecodeError, OSError):
            continue
        for n, line in enumerate(text.splitlines(), 1):
            for what, rx in SECRETS:
                if re.search(rx, line): hits.append(f'{p}:{n}: looks like {what}'); break
    return hits


BLOCKED = re.compile(r'(?i)(^|/)(\.env(\..*)?|settings\.local\.json|credentials[^/]*\.json|private\.md|id_(rsa|ed25519|ecdsa)[^/]*|[^/]*\.(pem|key|p12|pfx|jsonl|sqlite|db|keychain))$')


def private_values():
    """Values that must never be published: everything listed in ~/.agents/PRIVATE.md, this Mac's home path, the git email."""
    vals = {str(HOME)}
    pm = HOME / '.agents' / 'PRIVATE.md'
    if pm.exists():
        for line in pm.read_text().splitlines():
            if not line.lstrip().startswith('- ') or ': ' not in line: continue
            v = line.rsplit(': ', 1)[1].strip()
            for x in (re.findall(r'`([^`]+)`', v) or [v]):
                x = x.strip()
                if len(x) >= 6 and not x.startswith('<'): vals.add(x)
    email = run('git', 'config', 'user.email', cwd=SKILLS).stdout.strip()
    if email and not email.endswith('@users.noreply.github.com'): vals.add(email)   # that address is on every commit already
    return {v.lower() for v in vals}


def mask(v):
    return v[:2] + '…' + f' ({len(v)} characters)'


def gitleaks_files(root, files):
    """Run gitleaks on each file. Returns hit lines (secrets redacted). Missing gitleaks is a hit, not a pass."""
    from shutil import which
    if not which('gitleaks'): return ['gitleaks is not installed (brew install gitleaks); the auto-save needs it']
    hits = []
    for f in files:
        r = run('gitleaks', 'dir', root / f, '--no-banner', '--redact', '--exit-code', '9', '--report-format', 'json', '--report-path', '-', cwd=root)
        if r.returncode == 9:
            try: found = json.loads(r.stdout or '[]')
            except ValueError: found = [{}]
            for x in found: hits.append(f"{f}:{x.get('StartLine', '?')}: gitleaks found {x.get('Description', 'a secret')}")
        elif r.returncode not in (0, 9):
            hits.append(f'{f}: gitleaks could not check it: ' + (r.stderr.strip().splitlines() or ['unknown error'])[-1])
    return hits


def deep_scan(root, files, size_limit=5_000_000):
    """Every check a file must pass before it is published."""
    hits, priv = [], private_values()
    for p in files:
        if BLOCKED.search(p): hits.append(f'{p}: this kind of file is never published (agent settings, keys, transcripts, databases, .env)'); continue
        f = root / p
        try:
            if f.stat().st_size > size_limit: hits.append(f'{p}: the file is over {size_limit // 1_000_000} MB'); continue
            text = f.read_text()
        except (UnicodeDecodeError, OSError):
            continue
        low = text.lower()
        for v in priv:
            if v in low:
                n = low[:low.index(v)].count('\n') + 1
                hits.append(f'{p}:{n}: contains a private value from PRIVATE.md, the home path or the git email: {mask(v)}')
    return scan(root, files) + hits + gitleaks_files(root, [p for p in files if not BLOCKED.search(p) and (root / p).exists()])


def unpushed_problems(root, rel):
    """Older commits on this branch not yet on GitHub: they must pass the same checks."""
    if run('git', 'rev-parse', '@{u}', cwd=root).returncode: return [], 0
    n = int(run('git', 'rev-list', '--count', '@{u}..HEAD', cwd=root).stdout.strip() or 0)
    if not n: return [], 0
    probs = []
    files = [x for x in run('git', 'diff', '--name-only', '@{u}..HEAD', cwd=root).stdout.split('\n') if x]
    added = [l[1:] for l in run('git', 'diff', '-U0', '@{u}..HEAD', cwd=root).stdout.splitlines() if l.startswith('+') and not l.startswith('+++')]
    blob, priv = '\n'.join(added), private_values()
    for what, rx in SECRETS:
        if re.search(rx, blob): probs.append(f'an unpushed commit adds what looks like {what}')
    for v in priv:
        if v in blob.lower(): probs.append(f'an unpushed commit adds a private value: {mask(v)}')
    for x in files:
        if BLOCKED.search(x): probs.append(f'an unpushed commit adds {x}, a kind of file that is never published')
    from shutil import which
    if which('gitleaks'):
        r = run('gitleaks', 'git', '--no-banner', '--redact', '--exit-code', '9', '--log-opts', '@{u}..HEAD', '--report-format', 'json', '--report-path', '-', '.', cwd=root)
        if r.returncode == 9: probs.append('gitleaks found a secret in an unpushed commit')
        elif r.returncode: probs.append('gitleaks could not check the unpushed commits')
    else:
        probs.append('gitleaks is not installed, so the unpushed commits cannot be checked')
    return probs, n


def tidy_badge(root):
    """The commit hook re-stages .github/skills.json while a path-limited commit runs, leaving a stale copy staged. Unstage it when the file already matches the commit."""
    b = BADGE
    if (root / b).exists() and run('git', 'diff', '--quiet', 'HEAD', '--', b, cwd=root).returncode == 0:
        run('git', 'reset', '-q', '--', b, cwd=root)


def cmd_save(a):
    """Commit the skills folder (or only the named skills) and push. Run only when the person picked it."""
    lines, failed = doctor()
    if failed:
        print('\n'.join(lines)); die('save stopped: fix the FAIL lines first. Nothing was saved.')
    root, rel, live, gone, names = unsaved()
    want = [w.lower().lstrip('/$') for w in a.skills]
    for w in want:
        if w not in names: die(f'{w} has nothing to save. Changed skills: ' + (', '.join(names) or 'none') + '.')
    if want:
        keep = lambda p: changed_skill(p, rel) in want
        live, gone, names = [p for p in live if keep(p)], [p for p in gone if keep(p)], want
    hits = [] if a.not_secrets else deep_scan(root, live)
    if hits:
        print('\n'.join(hits)); die('save stopped: these look like secrets or are too big. Nothing was saved.')
    remote = run('git', 'remote', 'get-url', 'origin', cwd=root).stdout.strip()
    if names:
        paths = sorted({save_path(p, rel) for p in live + gone})
        msg = a.message or ('chore(skills): save ' + (', '.join(names) if len(names) <= 4 else f'{len(names)} skills'))
        r = run('git', 'add', '-A', '--', *paths, cwd=root)
        if r.returncode: die('git add failed:\n' + r.stderr)
        body = [] if len(names) <= 4 else ['-m', ', '.join(names)]
        r = run('git', 'commit', '-m', msg, *body, '--', *paths, cwd=root)
        if r.returncode: die('The commit was refused (nothing was pushed):\n' + r.stdout + r.stderr)
        tidy_badge(root)
        print('Committed: ' + run('git', 'log', '-1', '--format=%h %s', cwd=root).stdout.strip())
    elif run('git', 'rev-list', '--count', '@{u}..HEAD', cwd=root).stdout.strip() in ('', '0'):
        print(f'Nothing to save: every skill is already on GitHub ({remote}).'); return
    r = run('git', 'push', cwd=root)
    if r.returncode and 'no upstream' in r.stderr:
        branch = run('git', 'branch', '--show-current', cwd=root).stdout.strip()
        r = run('git', 'push', '-u', 'origin', branch, cwd=root)
    if r.returncode: die('The push failed. The commit is saved on this Mac only:\n' + r.stderr.strip())
    print(f'Pushed to {remote}.')
    left = unsaved()[4]
    if left: print(f'Still not on GitHub: {", ".join(left)}.')


def cmd_autosave(a):
    """Save the skills this chat changed, without asking, only when every check passes. Never skips a check."""
    root, rel, live, gone, names = unsaved()
    mine = set()
    for m in a.mine:
        mp = Path(m).expanduser()
        if mp.is_absolute():
            try: mp = mp.resolve().relative_to(root.resolve())
            except ValueError:
                try: mp = (Path(m).expanduser()).relative_to(HOME / '.agents' / 'skills'); mp = rel / mp
                except ValueError: die(f'--mine {m}: not inside the dotfiles repository')
        mine.add(str(mp))
    stopped, ok = [], []
    for w in [x.lower().lstrip('/$') for x in a.skills]:
        if w not in names: stopped.append(f'{w}: nothing changed, nothing to save'); continue
        files = [p for p in live + gone if changed_skill(p, rel) == w]
        foreign = [p for p in files if p not in mine]
        if foreign:
            stopped.append(f'{w}: has changes this chat did not make, so another chat may be working on it: ' + ', '.join(foreign[:5]) + (' …' if len(foreign) > 5 else '')); continue
        d = SKILLS / w
        if w not in RESERVED and (d / 'commands.json').exists():
            bad, _, _ = check_skill(d, True)
            if bad: stopped.append(f'{w}: its selfcheck fails: ' + '; '.join(bad)); continue
        hits = deep_scan(root, [p for p in files if p in live], size_limit=1_000_000)
        if hits: stopped.append(f'{w}: a safety check failed, nothing saved:\n  ' + '\n  '.join(hits)); continue
        ok.append((w, files))
    for x in stopped: print('STOPPED ' + x)
    if not ok: die('Nothing was saved.')
    run('git', 'fetch', '--quiet', cwd=root)
    probs, n = unpushed_problems(root, rel)
    if probs: die(f'Nothing was saved: {n} older commit(s) on this Mac are waiting to be pushed and failed the checks:\n  ' + '\n  '.join(probs))
    paths = sorted({str(p) for _, fs in ok for p in fs})
    names_ok = [w for w, _ in ok]
    msg = a.message or ('chore(skills): save ' + ', '.join(names_ok))
    if RULES_NAME in names_ok:
        d = run('git', 'diff', 'HEAD', '-U0', '--no-color', '--', *RULES, cwd=root).stdout.splitlines()
        shown = [l[6:] + ':' if l.startswith('+++ b/') else '  ' + l for l in d
                 if l.startswith('+++ b/') or (l[:1] in '+-' and not l.startswith(('+++', '---')))]
        print('Changed lines in the global rules (show these to Ivan):')
        print('\n'.join(shown[:80]) + (f'\n  … and {len(shown) - 80} more' if len(shown) > 80 else ''))
    r = run('git', 'add', '-A', '--', *paths, cwd=root)
    if r.returncode: die('git add failed, nothing saved:\n' + r.stderr)
    r = run('git', 'commit', '-m', msg, '--', *paths, cwd=root)
    if r.returncode: die('The commit was refused (nothing was pushed):\n' + r.stdout + r.stderr)
    tidy_badge(root)
    print('Committed: ' + run('git', 'log', '-1', '--format=%h %s', cwd=root).stdout.strip())
    behind = run('git', 'rev-list', '--count', 'HEAD..@{u}', cwd=root).stdout.strip()
    if behind not in ('', '0'):
        r = run('git', 'pull', '--rebase', '--autostash', '--quiet', cwd=root)
        if r.returncode:
            run('git', 'rebase', '--abort', cwd=root)
            die('GitHub has newer commits that clash with this one. The commit is saved on this Mac only; nothing was pushed:\n' + r.stderr.strip())
        print(f'Brought in {behind} newer commit(s) from GitHub first.')
    r = run('git', 'push', cwd=root)
    if r.returncode: die('The push failed. The commit is saved on this Mac only:\n' + r.stderr.strip())
    if n: print(f'Also pushed {n} older commit(s), which passed the same checks.')
    remote = run('git', 'remote', 'get-url', 'origin', cwd=root).stdout.strip()
    sha = run('git', 'rev-parse', 'HEAD', cwd=root).stdout.strip()
    web = re.sub(r'^git@github\.com:', 'https://github.com/', remote).removesuffix('.git')
    print(f'Pushed: {web}/commit/{sha}' if 'github.com' in web else f'Pushed to {remote}.')


def main():
    ap = argparse.ArgumentParser(prog='sg.py', description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter, add_help=False)
    ap.add_argument('--usage', action='help')
    sub = ap.add_subparsers(dest='cmd')
    sub.add_parser('help'); sub.add_parser('ls')
    p = sub.add_parser('table'); p.add_argument('skill', nargs='?')
    p = sub.add_parser('use'); p.add_argument('which')
    p = sub.add_parser('add'); p.add_argument('skill'); p.add_argument('--what')
    p = sub.add_parser('remove'); p.add_argument('which')
    p = sub.add_parser('new'); p.add_argument('name'); p.add_argument('--what', required=True); p.add_argument('--hidden', action='store_true'); p.add_argument('--project')
    p = sub.add_parser('selfcheck'); p.add_argument('skill', nargs='?'); p.add_argument('--check', action='store_true')
    p = sub.add_parser('link'); p.add_argument('--project')
    sub.add_parser('archived')
    for action in ('archive', 'restore'):
        sub.add_parser(action).add_argument('skill')
    sub.add_parser('sync')
    p = sub.add_parser('autosave'); p.add_argument('skills', nargs='+'); p.add_argument('--mine', nargs='+', required=True); p.add_argument('-m', '--message')
    p = sub.add_parser('save'); p.add_argument('skills', nargs='*'); p.add_argument('--not-secrets', action='store_true'); p.add_argument('-m', '--message')
    a = ap.parse_args()
    globals()['cmd_' + (a.cmd or 'help')](a)


if __name__ == '__main__':
    main()
