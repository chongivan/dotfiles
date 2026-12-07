#!/usr/bin/env python3
"""music-studio: one entry point for the skill's fixed steps. Standard library only.

  ms.py help                      print the command table (from commands.json)
  ms.py selfcheck [--check]       rewrite the table in SKILL.md and check the skill is in step
  ms.py doctor                    check the players and folders
  ms.py libs [word]               list catalogue instruments; --remote LIB lists every instrument file in a library
  ms.py fetch INSTRUMENT          download one instrument (asks for --yes-large above 200 MB)
  ms.py validate SONG.json        check the notes without rendering
  ms.py build SONG.json           validate, render each part, mix, cut the loop, export, check the audio
  ms.py score AUDIO               optional second opinion from a local listening model

Run any of them with -h for options."""
import argparse, array, json, math, os, re, shutil, struct, subprocess, sys, tempfile, tomllib, urllib.request
from pathlib import Path

SKILL = Path(__file__).resolve().parent.parent
HOME = Path(os.environ.get('MUSIC_STUDIO_HOME', Path.home() / '.local/share/music-studio'))
LIBS, CACHE = HOME / 'libs', HOME / 'cache'
SR = 48000
BIG_MB = 200
JOB_LUFS = {'tune': -25, 'answer': -29, 'chords': -33, 'arp': -31, 'bass': -30, 'beat': -31, 'pad': -32}
DRUMS = {'kick': 36, 'rim': 37, 'snare': 38, 'clap': 39, 'hat': 42, 'openhat': 46, 'pedalhat': 44, 'ride': 51, 'crash': 49,
         'lowtom': 45, 'hightom': 50, 'tambourine': 54, 'shaker': 70, 'maracas': 70, 'woodblock': 76, 'triangle': 81, 'claves': 75, 'cabasa': 69}
PC = {'C': 0, 'D': 2, 'E': 4, 'F': 5, 'G': 7, 'A': 9, 'B': 11}
CHORDS = {'': [0, 4, 7], 'm': [0, 3, 7], '7': [0, 4, 7, 10], 'maj7': [0, 4, 7, 11], 'm7': [0, 3, 7, 10], 'sus4': [0, 5, 7], 'sus2': [0, 2, 7],
          'dim': [0, 3, 6], 'aug': [0, 4, 8], '6': [0, 4, 7, 9], 'm6': [0, 3, 7, 9], 'add9': [0, 2, 4, 7], '9': [0, 2, 4, 7, 10], 'maj9': [0, 2, 4, 7, 11], 'm9': [0, 2, 3, 7, 10], '7sus4': [0, 5, 7, 10]}
SCALES = {'major': [0, 2, 4, 5, 7, 9, 11], 'minor': [0, 2, 3, 5, 7, 8, 10]}


def die(msg):
    print('ERROR: ' + msg, file=sys.stderr); sys.exit(1)


def run(cmd, **kw):
    return subprocess.run([str(c) for c in cmd], capture_output=True, text=True, **kw)


# ---------- commands.json, help, selfcheck ----------

def commands():
    return json.loads((SKILL / 'commands.json').read_text())['commands']


def table():
    rows = ['| Command | Short | What it does |', '|---|---|---|']
    for c in commands():
        name = c['name'] + (' ' + c['args'] if c.get('args') else '')
        rows.append(f"| `{name}` | `{c['short']}` | {c['what']} |")
    return '\n'.join(rows)


def cmd_help(a):
    print(table())


def catalogue():
    return tomllib.loads((SKILL / 'catalogue.toml').read_text())


def cmd_selfcheck(a):
    bad, skill = [], (SKILL / 'SKILL.md')
    text = skill.read_text()
    cs = commands()
    words = [c['name'] for c in cs] + [c['short'] for c in cs]
    for w in sorted(set(w for w in words if words.count(w) > 1)): bad.append(f'"{w}" is used by two commands in commands.json')
    for c in cs:
        for k in ('name', 'short', 'what', 'how'):
            if not c.get(k): bad.append(f"command {c.get('name')} has no \"{k}\"")
        if c.get('how', '').startswith('script:') and 'cmd_' + c['how'][7:] not in globals(): bad.append(f"command {c['name']} points at a script action that does not exist: {c['how']}")
        if c.get('how', '').startswith('read:') and not (SKILL / c['how'][5:]).exists(): bad.append(f"command {c['name']} points at a missing file: {c['how']}")
    m = re.search(r'^---\n(.*?)\n---\n', text, re.S)
    fm = m.group(1) if m else ''
    name = re.search(r'^name:\s*(\S+)', fm, re.M)
    desc = re.search(r"^description:\s*'(.*)'\s*$", fm, re.M)
    if not name or name.group(1) != SKILL.name: bad.append('the name in SKILL.md must match the folder name ' + SKILL.name)
    if not desc: bad.append("SKILL.md needs a single-quoted description on one line")
    elif len(desc.group(1)) > 1024: bad.append('the description is over 1,024 characters')
    if text.count('\n') > 500: bad.append('SKILL.md is over 500 lines; move detail into references/')
    for ref in re.findall(r'`((?:references|scripts|assets)/[\w./-]+)`', text):
        if not (SKILL / ref).exists(): bad.append('SKILL.md names a missing file: ' + ref)
    try:
        cat = catalogue(); ok = set(cat['allowed_licences'])
        for iid, i in cat['instrument'].items():
            lib = cat['library'].get(i['library'])
            if not lib: bad.append(f'instrument {iid} names an unknown library'); continue
            if lib['licence'] not in ok: bad.append(f"instrument {iid}: library licence {lib['licence']} is not on the allowed list")
    except Exception as e:
        bad.append('catalogue.toml does not read: ' + str(e))
    s, e = '<!-- commands:start -->', '<!-- commands:end -->'
    if s not in text or e not in text: bad.append('SKILL.md has lost its command table markers')
    else:
        new = text[:text.index(s) + len(s)] + '\n' + table() + '\n' + text[text.index(e):]
        if new != text:
            if a.check: bad.append('the command table in SKILL.md is out of date; run: ms.py selfcheck')
            else: skill.write_text(new); print('Rewrote the command table in SKILL.md from commands.json.')
    for b in bad: print('FAIL: ' + b)
    print('selfcheck: ' + ('FAILED' if bad else 'ok') + f' ({len(cs)} commands)')
    sys.exit(1 if bad else 0)


# ---------- players, catalogue, downloads ----------

def sfizz_bin():
    for p in (HOME / 'bin/sfizz_render', shutil.which('sfizz_render')):
        if p and Path(p).exists(): return Path(p), {}
    old = HOME / 'legacy/sfizz-intel/sfizz-1.2.3-macos/usr/local'
    if (old / 'bin/sfizz_render').exists(): return old / 'bin/sfizz_render', {'DYLD_LIBRARY_PATH': str(old / 'lib')}
    return None, {}


def cmd_doctor(a):
    ok = True
    for tool in ('fluidsynth', 'ffmpeg', 'git'):
        p = shutil.which(tool); print(f"{'ok  ' if p else 'MISSING'} {tool}: {p or 'install it with Homebrew'}"); ok &= bool(p)
    sf, _ = sfizz_bin()
    if sf:
        arch = run(['file', '-b', sf]).stdout.strip()
        print(f'ok   sfizz_render: {sf} ({arch})')
        if 'arm64' not in arch and os.uname().machine == 'arm64': print('     note: this sfizz is the Intel build; see references/rendering.md to rebuild it')
    else: print('MISSING sfizz_render: see references/rendering.md'); ok = False
    HOME.mkdir(parents=True, exist_ok=True); print(f'ok   shared folder: {HOME}')
    cat = catalogue()
    have = [i for i in cat['instrument'] if inst_ready(cat, i)]
    print(f"ok   instruments downloaded: {len(have)} of {len(cat['instrument'])} in the catalogue")
    sys.exit(0 if ok else 1)


def resolve(cat, ref):
    """An instrument reference -> dict(library, lib, player, path/file, bank, program, drums, id).
    ref is a catalogue id ("harp"), or ad hoc "library:File.sfz", or "library:bank:program" for a SoundFont."""
    if ref in cat['instrument']:
        i = dict(cat['instrument'][ref]); i['id'] = ref
    elif ':' in ref:
        lib, rest = ref.split(':', 1)
        if lib not in cat['library']: die(f'unknown library "{lib}" in instrument "{ref}"')
        if cat['library'][lib]['player'] == 'sfizz': i = {'library': lib, 'file': rest, 'id': ref}
        else:
            b, p = rest.split(':'); i = {'library': lib, 'bank': int(b), 'program': int(p), 'drums': int(b) == 128, 'id': ref}
    else: die(f'unknown instrument "{ref}". Run: ms.py libs')
    i['lib'] = cat['library'][i['library']]; i['player'] = i['lib']['player']
    i['path'] = LIBS / i['library'] / (i['file'] if i['player'] == 'sfizz' else i['lib']['file'])
    return i


def sfz_read(path, seen=None):
    """Read an SFZ file (following #include) -> (list of sample paths relative to the sfz folder, lowest key, highest key)."""
    seen = seen or set()
    if path in seen or not path.exists(): return [], None, None
    seen.add(path)
    text = re.sub(r'//.*', '', path.read_text(errors='replace'))
    samples, keys, dpath = [], [], ''
    for inc in re.findall(r'#include\s+"([^"]+)"', text):
        s, lo, hi = sfz_read(path.parent / inc.replace('\\', '/'), seen); samples += s; keys += [k for k in (lo, hi) if k is not None]
    for m in re.finditer(r'(\w+)=(.*?)(?=\s+\w+=|\s*<|\s*$)', text, re.M):
        k, v = m.group(1), m.group(2).strip()
        if k == 'default_path': dpath = v.replace('\\', '/')
        elif k == 'sample' and not v.startswith('*'): samples.append((dpath + v.replace('\\', '/')).lstrip('/'))
        elif k in ('lokey', 'hikey', 'key'):
            n = sfz_key(v)
            if n is not None: keys.append(n)
    return samples, (min(keys) if keys else None), (max(keys) if keys else None)


def sfz_key(v):
    if re.fullmatch(r'-?\d+', v): return int(v)
    m = re.fullmatch(r'([a-gA-G])([#b]?)(-?\d)', v)
    return (PC[m.group(1).upper()] + (m.group(2) == '#') - (m.group(2) == 'b') + 12 * (int(m.group(3)) + 1)) if m else None


def inst_ready(cat, ref):
    i = resolve(cat, ref)
    if not i['path'].exists(): return False
    if i['player'] != 'sfizz': return True
    samples, _, _ = sfz_read(i['path'])
    return bool(samples) and all((i['path'].parent / s).exists() for s in samples)


def inst_range(i):
    if i['player'] == 'sfizz' and i['path'].exists():
        _, lo, hi = sfz_read(i['path'])
        if lo is not None: return lo, hi
    if i.get('low') and i.get('high'): return pitch(i['low']), pitch(i['high'])
    return None


def gh_tree(lib, l):
    """File list with sizes for a GitHub library, from the public API (cached)."""
    f = CACHE / f'{lib}.tree.json'
    if not f.exists():
        m = re.match(r'https://github.com/([^/]+/[^/.]+)', l['repo'])
        url = f"https://api.github.com/repos/{m.group(1)}/git/trees/{l['branch']}?recursive=1"
        CACHE.mkdir(parents=True, exist_ok=True)
        with urllib.request.urlopen(urllib.request.Request(url, headers={'User-Agent': 'music-studio'}), timeout=30) as r: f.write_bytes(r.read())
    return [t for t in json.loads(f.read_text())['tree'] if t['type'] == 'blob']


def cmd_libs(a):
    cat = catalogue()
    if a.remote:
        l = cat['library'].get(a.remote) or die('unknown library ' + a.remote)
        if l['kind'] != 'git': die(f"{a.remote} is one SoundFont file; its sounds are General MIDI programs, use \"{a.remote}:bank:program\"")
        known = {i['file'] for i in cat['instrument'].values() if i['library'] == a.remote and 'file' in i}
        for t in gh_tree(a.remote, l):
            if t['path'].lower().endswith('.sfz') and (not a.word or a.word.lower() in t['path'].lower()):
                print(f"{a.remote}:{t['path']}" + ('   (in catalogue)' if t['path'] in known else ''))
        print(f'\nUse one in a song as "{a.remote}:<path>", fetch it with: ms.py fetch "{a.remote}:<path>". Add good ones to catalogue.toml.')
        return
    print('| Instrument | Family | Library | Licence | Player | Downloaded | Note |\n|---|---|---|---|---|---|---|')
    for iid, i in cat['instrument'].items():
        l = cat['library'][i['library']]
        line = f"| `{iid}` | {i.get('family', '')} | {i['library']} | {l['licence']} | {l['player']} | {'yes' if inst_ready(cat, iid) else 'no'} | {i.get('note', '')} |"
        if not a.word or a.word.lower() in line.lower(): print(line)
    print('\nLibraries: ' + '; '.join(f"{k} ({v['name']}, {v['licence']})" for k, v in cat['library'].items()))
    print('More instruments than these: ms.py libs --remote <library> [word]')


def cmd_fetch(a):
    cat = catalogue(); i = resolve(cat, a.instrument); l = i['lib']; d = LIBS / i['library']
    if l['licence'] not in cat['allowed_licences']: die(f"{i['library']} is {l['licence']}, which is not on the allowed list in catalogue.toml")
    if inst_ready(cat, a.instrument): print(f"{a.instrument}: already downloaded at {i['path']}"); return
    if l['kind'] == 'file':
        if l.get('size_mb', 0) > BIG_MB and not a.yes_large: die(f"{l['file']} is about {l['size_mb']} MB. Ask the user first, then run again with --yes-large")
        d.mkdir(parents=True, exist_ok=True)
        r = run(['curl', '-fL', '--retry', '2', '-A', 'music-studio', '-o', d / l['file'], l['url']])
        if r.returncode: die('download failed: ' + r.stderr[-300:])
        if l.get('licence_url'): run(['curl', '-fsL', '-A', 'music-studio', '-o', d / 'LICENCE.txt', l['licence_url']])
        print(f"downloaded {d / l['file']}"); return
    git = lambda *x: run(['git', '-C', d, *x])
    if not (d / '.git').exists():
        LIBS.mkdir(parents=True, exist_ok=True)
        r = run(['git', 'clone', '--quiet', '--filter=blob:none', '--no-checkout', '--depth', '1', '--branch', l['branch'], l['repo'], d])
        if r.returncode: die('clone failed: ' + r.stderr[-300:])
        git('sparse-checkout', 'set', '--no-cone', '/LICENSE', '/LICENSE.txt', '/LICENSE.md', '/Readme.txt', '/README.md'); git('checkout', '--quiet')
    have = [p for p in git('sparse-checkout', 'list').stdout.splitlines() if p]
    add = lambda pats: git('sparse-checkout', 'set', '--no-cone', *dict.fromkeys(have + pats))
    r = add(['/' + i['file']]); have.append('/' + i['file'])
    if not i['path'].exists(): die(f"{i['file']} is not in {i['library']} ({r.stderr.strip()[-200:]}). List what is there: ms.py libs --remote {i['library']}")
    samples, _, _ = sfz_read(i['path'])
    rel = i['path'].parent.relative_to(d)
    dirs = sorted({'/' + str((rel / s).parent).replace('\\', '/').strip('./') + '/' for s in samples})
    try:
        mb = sum(t['size'] for t in gh_tree(i['library'], l) if any(('/' + t['path']).startswith(x) for x in dirs)) / 1e6
        if mb > BIG_MB and not a.yes_large: die(f'{a.instrument} needs about {mb:.0f} MB of samples. Ask the user first, then run again with --yes-large')
        print(f'{a.instrument}: about {mb:.0f} MB')
    except SystemExit: raise
    except Exception as e: print(f'(could not estimate the size: {e})')
    r = add(dirs)
    missing = [s for s in samples if not (i['path'].parent / s).exists()]
    if missing: die(f"{len(missing)} of {len(samples)} sample files are missing after download, for example {missing[0]}. This instrument is broken in the library; pick another.")
    print(f"downloaded {a.instrument}: {len(samples)} samples at {i['path']}")


# ---------- the song file ----------

def pitch(p):
    m = re.fullmatch(r'([A-G])([#b]?)(-?\d)', str(p))
    if not m: return None
    return PC[m.group(1)] + (m.group(2) == '#') - (m.group(2) == 'b') + 12 * (int(m.group(3)) + 1)


def chord(c):
    m = re.fullmatch(r'([A-G])([#b]?)(maj7|maj9|m7|m9|m6|m|7sus4|7|9|6|sus4|sus2|dim|aug|add9)?(?:/([A-G])([#b]?))?', c)
    if not m: return None
    root = (PC[m.group(1)] + (m.group(2) == '#') - (m.group(2) == 'b')) % 12
    return {(root + x) % 12 for x in CHORDS[m.group(3) or '']}


def load_song(path):
    try: s = json.loads(Path(path).read_text())
    except Exception as e: die(f'{path} is not valid JSON: {e}')
    return s


def validate(s, cat):
    """-> (errors, warnings, facts). Never repairs anything."""
    E, W = [], []
    for k in ('title', 'bpm', 'meter', 'key', 'grid', 'parts', 'sections', 'form'):
        if k not in s: E.append(f'the song has no "{k}"')
    if E: return E, W, {}
    if not 40 <= s['bpm'] <= 220: E.append('bpm must be between 40 and 220')
    km = re.fullmatch(r'([A-G])([#b]?) (major|minor)', s['key'])
    if not km: E.append('key must look like "G major" or "F# minor"')
    spb = s['grid'] * s['meter'][0] * 4 / s['meter'][1]
    if spb != int(spb): E.append('grid and meter do not give a whole number of slots per bar')
    spb = int(spb)
    for sec in s['form']:
        if sec not in s['sections']: E.append(f'form names section "{sec}" which does not exist')
    if E: return E, W, {}
    tonic = (PC[km.group(1)] + (km.group(2) == '#') - (km.group(2) == 'b')) % 12
    scale = {(tonic + x) % 12 for x in SCALES[km.group(3)]}
    if km.group(3) == 'minor': scale.add((tonic + 11) % 12)
    insts = {}
    for pn, p in s['parts'].items():
        if p.get('job') not in JOB_LUFS: E.append(f'part {pn}: job must be one of {", ".join(JOB_LUFS)}'); continue
        try: insts[pn] = resolve(cat, p['instrument'])
        except SystemExit: E.append(f"part {pn}: unknown instrument \"{p.get('instrument')}\""); continue
        if insts[pn]['lib']['licence'] not in cat['allowed_licences']: E.append(f"part {pn}: {insts[pn]['library']} has a licence that is not allowed")
    if E: return E, W, {}
    strong = {0, spb // 2} if s['meter'][0] % 2 == 0 else {0}
    total, inscale, counts = 0, 0, {pn: 0 for pn in s['parts']}
    for sn, sec in s['sections'].items():
        bars = sec.get('bars')
        ch = sec.get('chords', [])
        if not isinstance(bars, int) or bars < 1: E.append(f'section {sn}: "bars" must be a whole number'); continue
        if len(ch) != bars: E.append(f'section {sn}: {len(ch)} chords for {bars} bars; give one chord per bar')
        tones = [chord(c) for c in ch]
        for b, c in enumerate(ch):
            if tones[b] is None: E.append(f'section {sn} bar {b + 1}: cannot read chord "{c}"')
        sounding = {}
        for pn, notes in sec.get('notes', {}).items():
            if pn not in s['parts']: E.append(f'section {sn}: notes for a part that does not exist: {pn}'); continue
            i = insts[pn]; drums = bool(i.get('drums')); rng = None if drums else inst_range(i); last = {}
            good = strongn = 0
            for n in notes:
                where = f'section {sn}, part {pn}, note {n}'
                if not (isinstance(n, list) and len(n) == 5): E.append(where + ': a note is [bar, slot, length, pitch, loudness]'); continue
                bar, slot, ln, pt, vel = n
                if not (isinstance(bar, int) and 1 <= bar <= bars): E.append(where + f': bar must be 1 to {bars}'); continue
                if not (isinstance(slot, (int, float)) and 0 <= slot < spb): E.append(where + f': slot must be 0 to {spb - 1}'); continue
                if not (isinstance(ln, (int, float)) and ln > 0): E.append(where + ': length must be above 0'); continue
                if not (isinstance(vel, int) and 1 <= vel <= 127): E.append(where + ': loudness must be 1 to 127'); continue
                start = (bar - 1) * spb + slot
                if drums:
                    if pt not in DRUMS: E.append(where + f': drum name must be one of {", ".join(DRUMS)}')
                    counts[pn] += 1; continue
                mp = pitch(pt)
                if mp is None: E.append(where + ': pitch must look like D5, F#4 or Bb3'); continue
                if start + ln > bars * spb + 1e-9: E.append(where + ': the note runs past the end of its section')
                if rng and not rng[0] <= mp <= rng[1]: E.append(where + f': outside what {i["id"]} can play (MIDI {rng[0]} to {rng[1]}); it would be silent')
                if mp in last and last[mp] > start + 1e-9: W.append(where + ': overlaps the same pitch in this part')
                last[mp] = start + ln; counts[pn] += 1; total += 1; inscale += mp % 12 in scale
                if s['parts'][pn]['job'] == 'tune' and slot in strong and ln >= s['grid'] / 2 and bar <= len(tones) and tones[bar - 1]:
                    strongn += 1; good += mp % 12 in tones[bar - 1]
                if slot in strong and ln >= s['grid'] / 2: sounding.setdefault((bar, slot), []).append((pn, mp, pt))
            if strongn >= 4 and good / strongn < 0.7: W.append(f'section {sn}, part {pn}: only {good} of {strongn} strong-beat notes are chord notes; the tune may fight the chords')
        for (bar, slot), ns in sounding.items():
            for x in range(len(ns)):
                for y in range(x + 1, len(ns)):
                    if ns[x][0] != ns[y][0] and (ns[x][1] - ns[y][1]) % 12 in (1, 11): W.append(f'section {sn} bar {bar} slot {slot}: {ns[x][0]} {ns[x][2]} clashes with {ns[y][0]} {ns[y][2]} (a semitone apart)')
    for pn, c in counts.items():
        if c == 0: W.append(f'part {pn} has no notes')
    if total and inscale / total < 0.9: W.append(f'only {inscale * 100 // total}% of notes are in {s["key"]}; check the key or the accidentals')
    bars = sum(s['sections'][x]['bars'] for x in s['form'])
    last = s['sections'][s['form'][-1]]
    secs = bars * s['meter'][0] * 4 / s['meter'][1] * 60 / s['bpm']
    facts = {'bars': bars, 'seconds': round(secs, 3), 'slots_per_bar': spb, 'notes': counts, 'last_chord': (last.get('chords') or ['?'])[-1], 'first_chord': (s['sections'][s['form'][0]].get('chords') or ['?'])[0], 'once': s.get('loop', True) is False}
    return E, W[:40], facts


def print_check(E, W, facts):
    for e in E: print('FAIL: ' + e)
    for w in W: print('warn: ' + w)
    if facts and facts['once']: print(f"{facts['bars']} bars, {facts['seconds']} s, plays once; notes per part: {facts['notes']}; ends on {facts['last_chord']}")
    elif facts: print(f"{facts['bars']} bars, {facts['seconds']} s per loop; notes per part: {facts['notes']}; last chord {facts['last_chord']} leads back to {facts['first_chord']}")


def cmd_validate(a):
    E, W, facts = validate(load_song(a.song), catalogue()); print_check(E, W, facts)
    print('notes: ' + ('FAILED' if E else 'ok'))
    sys.exit(1 if E else 0)


# ---------- notes -> MIDI ----------

def vlq(n):
    b = [n & 127]; n >>= 7
    while n: b.append((n & 127) | 128); n >>= 7
    return bytes(reversed(b))


def midi_part(s, pn, inst, passes, volume, out, tail=0.0):
    PPQ = 480; tps = PPQ / s['grid']; spb = int(s['grid'] * s['meter'][0] * 4 / s['meter'][1])
    drums = bool(inst.get('drums')); ch = 9 if drums else 0; ev = []
    if inst['player'] == 'fluidsynth':
        if not drums: ev += [(0, 0, bytes([0xB0 | ch, 0, inst.get('bank', 0)]))]
        ev += [(0, 0, bytes([0xC0 | ch, inst.get('program', 0)]))]
    ev += [(0, 0, bytes([0xB0 | ch, 7, volume]))]
    t0, notes = 0, []
    for _ in range(passes):
        for sn in s['form']:
            sec = s['sections'][sn]
            for bar, slot, ln, pt, vel in sec.get('notes', {}).get(pn, []):
                on = int(round((t0 + (bar - 1) * spb + slot) * tps)); off = on + (60 if drums else max(30, int(round(ln * tps)) - 10))
                notes.append([on, off, DRUMS[pt] if drums else pitch(pt), vel])
            t0 += sec['bars'] * spb
    end = int(round(t0 * tps + tail * s['bpm'] / 60 * PPQ))   # tail: seconds of silence after the last bar, so the last notes can ring out
    # A pitch struck again while it still sounds (a harp re-plucking a ringing string): end the earlier note just
    # before the new one, or its note-off would cut the new note short.
    notes.sort(key=lambda n: (n[2], n[0]))
    for k in range(len(notes) - 1):
        if notes[k][2] == notes[k + 1][2] and notes[k][1] >= notes[k + 1][0]: notes[k][1] = max(notes[k][0] + 1, notes[k + 1][0] - 5)
    for on, off, note, vel in notes:
        ev += [(on, 1, bytes([0x90 | ch, note, vel])), (off, 0, bytes([0x80 | ch, note, 0]))]
    # sfizz stops at the last event, not at the end-of-track mark, so a tail needs an event at its end (a repeat of the volume).
    if tail: ev += [(end, 2, bytes([0xB0 | ch, 7, volume]))]
    ev.sort(key=lambda e: (e[0], e[1]))
    def track(events, endtick):
        d, t = b'', 0
        for tick, _, msg in events: d += vlq(tick - t) + msg; t = tick
        d += vlq(max(0, endtick - t)) + b'\xff\x2f\x00'
        return b'MTrk' + struct.pack('>I', len(d)) + d
    den = {1: 0, 2: 1, 4: 2, 8: 3, 16: 4}[s['meter'][1]]
    head = [(0, 0, b'\xff\x51\x03' + struct.pack('>I', int(60_000_000 / s['bpm']))[1:]), (0, 0, b'\xff\x58\x04' + bytes([s['meter'][0], den, 24, 8]))]
    Path(out).write_bytes(b'MThd' + struct.pack('>IHHH', 6, 1, 2, PPQ) + track(head, end) + track(ev, end))


# ---------- render, mix, check ----------

def ff(*args):
    r = run(['ffmpeg', '-hide_banner', '-nostats', '-y', *args])
    if r.returncode: die('ffmpeg failed: ' + r.stderr[-500:])
    return r.stderr


def loudness(f, pre=()):
    err = ff(*pre, '-i', f, '-af', 'ebur128=peak=true', '-f', 'null', '-')
    i = re.findall(r'I:\s+(-?[\d.]+|-inf) LUFS', err); p = re.findall(r'Peak:\s+(-?[\d.]+|-inf) dBFS', err)
    return (float(i[-1]) if i and i[-1] != '-inf' else -99.0), (float(p[-1]) if p and p[-1] != '-inf' else -99.0)


def render_stem(inst, mid, wav):
    if inst['player'] == 'fluidsynth':
        r = run(['fluidsynth', '-ni', '-q', '-r', SR, '-R', '0', '-C', '0', '-g', '0.5', '-O', 's24', '-T', 'wav', '-F', wav, inst['path'], mid])
    else:
        sf, env = sfizz_bin()
        if not sf: die('sfizz_render is not installed; run: ms.py doctor')
        r = run([sf, '--sfz', inst['path'], '--midi', mid, '--wav', wav, '--samplerate', SR, '--quality', '3', '--polyphony', '256', '--use-eot'], env={**os.environ, **env})
    if r.returncode or not Path(wav).exists(): die(f"rendering {inst['id']} failed: {(r.stderr or r.stdout)[-400:]}")


def cmd_build(a):
    cat = catalogue(); s = load_song(a.song)
    E, W, facts = validate(s, cat); print_check(E, W, facts)
    if E: print('notes: FAILED, nothing rendered'); sys.exit(1)
    cfg = project_config()
    slug = a.name or Path(a.song).name.replace('.song.json', '').replace('.json', '')
    out = Path(a.out or cfg.get('out_dir') or Path(a.song).resolve().parent); out.mkdir(parents=True, exist_ok=True)
    work = Path(a.work or tempfile.mkdtemp(prefix='music-studio-')) / slug; work.mkdir(parents=True, exist_ok=True)
    L = facts['seconds']; n0, n1 = round(L * SR), round(2 * L * SR)
    # A song with "loop": false plays once: one pass, then the last notes ring out and fade to silence.
    once = facts['once']; tail = min(max(float(s.get('mix', {}).get('tail', 4)), 1), 12) if once else 0.0
    loud = []
    report = [f"# {s['title']} ({slug})", f"{facts['bars']} bars, {s['bpm']} BPM, {s['key']}, " + (f'plays once, {L:.2f} s of music and {tail:g} s to ring out' if once else f'loop {L:.2f} s'), '', '| Part | Instrument | Peak dBFS | Level LUFS | Target |', '|---|---|---|---|---|']
    bad, stems, credits = [], [], {}
    for pn, p in s['parts'].items():
        if not facts['notes'][pn]: continue
        inst = resolve(cat, p['instrument'])
        if not inst_ready(cat, p['instrument']): die(f"instrument {p['instrument']} is not downloaded; run: ms.py fetch \"{p['instrument']}\"")
        mid, wav = work / f'{pn}.mid', work / f'{pn}.wav'; vol = 100
        for attempt in range(4):
            midi_part(s, pn, inst, 1 if once else 3, vol, mid, tail); render_stem(inst, mid, wav)
            _, peak = loudness(wav)
            if peak < -0.5: break
            vol = int(vol * 0.6)   # a stem at full scale has clipped; render it again quieter
        else: bad.append(f'part {pn} still clips after three quieter renders')
        lufs, _ = loudness(wav, ('-t', f'{L:.6f}') if once else ('-ss', f'{L:.6f}', '-t', f'{L:.6f}'))
        target = p.get('lufs', JOB_LUFS[p['job']])
        if lufs < -70: bad.append(f'part {pn} is silent although it has notes (missing samples or notes out of range)')
        report.append(f"| {pn} | {inst['id']} | {peak:.1f} | {lufs:.1f} | {target} |")
        stems.append((wav, target - lufs, p['job'])); credits[inst['library']] = inst['lib']
        if target - lufs > 24: loud.append(f"WARN part {pn} is turned up {target - lufs:.0f} dB to reach {target} LUFS: it has very few or very soft notes, so each one will be far louder than written. Give it its own lower `lufs`.")
    if bad:
        for b in bad: print('FAIL: ' + b)
        sys.exit(1)
    ins, fc = [], ''
    for k, (wav, g, _) in enumerate(stems):
        ins += ['-i', wav]; fc += f'[{k}:a]aformat=sample_rates={SR}:channel_layouts=stereo,volume={g:.2f}dB[a{k}];'
    n = len(stems); mix = s.get('mix', {}); wet = min(max(mix.get('reverb', 0.28), 0), 0.5)
    labels = [f'[a{k}]' for k in range(n)]
    # Echo: repeats of the music in time with the beat, each quieter than the last. Bass and beat stay dry, or the
    # low end and the pulse smear. It runs over all three passes before the cut, so the loop's start already
    # carries the echoes of its end.
    amount = min(max(mix.get('echo', 0), 0), 0.5)
    echoed = [k for k in range(n) if stems[k][2] not in ('bass', 'beat')]
    if amount > 0 and echoed:
        step = 60000 / s['bpm'] * mix.get('echo_beats', 0.75); fb = min(max(mix.get('echo_feedback', 0.3), 0), 0.7)
        taps = [(step * (j + 1), amount * fb ** j) for j in range(6) if amount * fb ** j >= 0.004]
        fc += ''.join(labels[k] for k in echoed) + f"amix=inputs={len(echoed)}:normalize=0,aecho=1:1:{'|'.join(f'{d:.3f}' for d, _ in taps)}:{'|'.join(f'{g:.4f}' for _, g in taps)}[echo];"
        labels = ['[echo]'] + [labels[k] for k in range(n) if k not in echoed]
    fc += ''.join(labels) + f'amix=inputs={len(labels)}:normalize=0,asplit[dry][w];[w][{n}:a]afir=dry=0:wet=1[wet];[dry][wet]amix=inputs=2:weights=1 {wet}:normalize=0'
    full, loop = work / 'three-passes.wav', work / 'loop.wav'
    ff(*ins, '-i', SKILL / 'assets/room-48k.wav', '-filter_complex', fc, '-c:a', 'pcm_f32le', full)
    # Keep the middle pass. Its last 50 ms are cross-faded into the 50 ms that came just before it in the render,
    # so the last sample of the loop is the one that really preceded its first sample: no click at the restart,
    # even when the player picks different recordings of a note on each pass.
    X = SR // 20
    cut = (f'[0:a]asplit=3[a][b][c];[a]atrim=start_sample={n0}:end_sample={n1 - X},asetpts=N/SR/TB[head];'
           f'[b]atrim=start_sample={n1 - X}:end_sample={n1},asetpts=N/SR/TB[tail];[c]atrim=start_sample={n0 - X}:end_sample={n0},asetpts=N/SR/TB[pre];'
           f'[tail][pre]acrossfade=ns={X}:c1=tri:c2=tri[x];[head][x]concat=n=2:v=0:a=1')
    if once:
        total = round((L + tail) * SR); fade = min(tail, 2.0)
        cut = f'[0:a]apad,atrim=end_sample={total},afade=t=out:st={L + tail - fade:.6f}:d={fade:.6f}'
    ff('-i', full, '-filter_complex', cut, '-c:a', 'pcm_f32le', loop)
    target = cfg.get('lufs', -20); lufs, tp = loudness(loop); gain = target - lufs
    if tp + gain > -1: gain = -1 - tp
    final = work / 'final.wav'; ff('-i', loop, '-af', f'volume={gain:.2f}dB', '-c:a', 'pcm_s24le', final)
    outs = []
    for fmt in cfg.get('formats', ['m4a']):
        f = out / f'{slug}.{ {"m4a": "m4a", "opus": "ogg", "wav": "wav"}[fmt] }'
        codec = {'m4a': ['-c:a', 'aac', '-b:a', f"{cfg.get('aac_kbps', 96)}k", '-movflags', '+faststart'], 'opus': ['-c:a', 'libopus', '-b:a', '80k'], 'wav': ['-c:a', 'pcm_s16le']}[fmt]
        ff('-i', final, *codec, f); outs.append(f)
    song_out = out / f'{slug}.song.json'
    if Path(a.song).resolve() != song_out.resolve(): shutil.copyfile(a.song, song_out)
    report += [''] + loud + audio_check(final, work, target, L, tail if once else None)
    report += ['', 'Sounds used: ' + '; '.join(f"{l['name']} ({l['licence']})" for l in credits.values())]
    report += ['', 'Files: ' + ', '.join(str(f) for f in outs + [song_out]), f'Working files (stems, pictures): {work}', 'Nobody has listened to this yet.']
    (work / 'report.md').write_text('\n'.join(report)); print('\n'.join(report))


def mono16(f):
    raw = subprocess.run(['ffmpeg', '-v', 'error', '-i', str(f), '-ac', '1', '-f', 's16le', '-'], capture_output=True).stdout
    x = array.array('h'); x.frombytes(raw[:len(raw) // 2 * 2]); return x


def audio_check(f, work, target, L, tail=None):
    lines = []
    lufs, tp = loudness(f)
    lines.append(f"{'ok  ' if abs(lufs - target) <= 0.7 else 'WARN'} loudness {lufs:.1f} LUFS (target {target}), true peak {tp:.1f} dBTP")
    if tp > -1.0: lines.append('WARN true peak is above -1 dBTP')
    x = mono16(f)
    if tail is not None and len(x) > SR:
        secs = len(x) / SR; last = max(abs(v) for v in x[-SR // 20:]); body = max(abs(v) for v in x[::20])
        lines.append(f"{'ok  ' if last <= 3 else 'WARN'} ending: the last 50 ms peak at {last} of 32768 (it must end in silence, or the stop will click)")
        before = max(abs(v) for v in x[round((L + tail - min(tail, 2.0)) * SR) - SR // 10:round((L + tail - min(tail, 2.0)) * SR)])
        lines.append(f"{'ok  ' if before <= body * 0.25 else 'WARN'} ring-out: when the fade starts the sound is at {before * 100 // max(1, body)}% of the loudest moment (over 25% means the tail is too short; raise `mix.tail`)")
        lines.append(f"{'ok  ' if abs(secs - L - tail) < 0.001 else 'WARN'} length {secs:.3f} s ({L:.3f} s of music and {tail:g} s to ring out)")
        quiet = sum(1 for k in range(0, round(L * SR) - SR, SR) if max(abs(v) for v in x[k:k + SR:50]) < 30)
        if quiet: lines.append(f'WARN {quiet} whole seconds inside the music are silent')
    elif len(x) > SR:
        # The join: the step from the last sample to the first, against the biggest ordinary step in the 10 ms either side.
        near = list(x[-480:]) + list(x[:480])
        local = max(1, max(abs(near[k + 1] - near[k]) for k in range(len(near) - 1) if k != 479))
        jump = abs(x[0] - x[-1])
        lines.append(f"{'ok  ' if jump <= 2 * local else 'WARN'} loop seam: the step across the join is {jump}; the biggest ordinary step right around it is {local} (a join step over twice that would click)")
        secs = len(x) / SR
        lines.append(f"{'ok  ' if abs(secs - L) < 0.001 else 'WARN'} length {secs:.3f} s (the notes say {L:.3f} s)")
        quiet = sum(1 for k in range(0, len(x) - SR, SR) if max(abs(v) for v in x[k:k + SR:50]) < 30)
        if quiet: lines.append(f'WARN {quiet} whole seconds are silent')
    pic = work / 'spectrogram.png'
    ff('-i', f, '-lavfi', 'showspectrumpic=s=1200x480:legend=1:scale=log:fscale=log', pic)
    lines.append(f'Spectrogram to look at: {pic}')
    return lines


def project_config():
    d = Path.cwd()
    for p in [d, *d.parents]:
        f = p / '.music-studio/config.toml'
        if f.exists():
            c = tomllib.loads(f.read_text())
            if c.get('out_dir'): c['out_dir'] = str((p / c['out_dir']).resolve())
            return c
        if (p / '.git').exists(): break
    return {}


def cmd_score(a):
    if not shutil.which('uvx'): die('uvx is not installed, so the listening model cannot run')
    r = run(['uvx', '--from', 'audiobox_aesthetics', 'audio-aes', '--help'])
    die('score is not set up on this machine yet; see references/checks.md' if r.returncode else 'see references/checks.md for how to run the listening model')


def main():
    ap = argparse.ArgumentParser(prog='ms.py', description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    sub = ap.add_subparsers(dest='cmd')
    sub.add_parser('help')
    p = sub.add_parser('selfcheck'); p.add_argument('--check', action='store_true', help='do not rewrite SKILL.md, only fail if it is out of date')
    sub.add_parser('doctor')
    p = sub.add_parser('libs'); p.add_argument('word', nargs='?'); p.add_argument('--remote', metavar='LIBRARY')
    p = sub.add_parser('fetch'); p.add_argument('instrument'); p.add_argument('--yes-large', action='store_true')
    p = sub.add_parser('validate'); p.add_argument('song')
    p = sub.add_parser('build'); p.add_argument('song'); p.add_argument('--out'); p.add_argument('--work'); p.add_argument('--name')
    p = sub.add_parser('score'); p.add_argument('audio')
    a = ap.parse_args()
    globals()['cmd_' + (a.cmd or 'help')](a)


if __name__ == '__main__':
    main()
