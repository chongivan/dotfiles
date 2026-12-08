---
name: music-studio
description: 'Compose and render looping background music from a text description, using free recorded instruments (FluidSynth, sfizz) and automatic checks for an agent that cannot hear. Use for game music, background music, BGM, loops, jingles, changing or re-rendering a song, or finding and downloading free instruments. Invoked as /music-studio or $music-studio with a command: help (h), gen (g), edit (e).'
---

# music-studio

You write the notes as data. Fixed scripts do everything else: check the notes, play each part on recorded instruments, mix, cut a seamless loop, check the audio. You cannot hear, so never say a track sounds good; report what the checks say and let the person listen.

**If you change any file in this skill, run `python3 ~/.agents/skills/music-studio/scripts/ms.py selfcheck` before you finish.** Commands are added, renamed or removed only in `commands.json`; selfcheck writes the table below from it.

The script is `~/.agents/skills/music-studio/scripts/ms.py` (called `ms.py` below; run it with `python3`, it needs no installs).

## Commands

<!-- commands:start -->
| Command | Short | What it does |
|---|---|---|
| `help` | `h` | Show this list of commands. |
| `gen <what the music is and where it plays>` | `g` | Compose new music from a description and render two different takes to choose from. |
| `edit <song> <change>` | `e` | Change an existing song ("slower", "more watery", "use the VCSL harp") and render it as the next version. |
| `libs [word]` | `l` | List the instruments: library, licence, and whether each is downloaded. |
| `fetch <instrument>` | `f` | Download one instrument into the shared folder and check every sound file arrived. |
| `doctor` | `d` | Check the players (FluidSynth, sfizz, ffmpeg) and the shared folder are working. |
| `selfcheck` | `s` | For agents changing this skill: rewrite the command table in SKILL.md and check nothing is out of step. |
<!-- commands:end -->

How to read a request:

- Nothing after the skill name, or `help` / `h`: reply with the command table above, copied exactly, and nothing else. No tool call, no thinking aloud, no extra words. (The table is already in front of you; `ms.py help` prints the same one for people in a terminal.)
- First word is a command or its short form: do that command.
- Anything else: treat the whole text as a `gen` description, and say so.
- `libs`, `fetch`, `doctor`, `selfcheck`: run `ms.py <command> <the rest>` and show the output.

## gen

1. **Read the project's taste**, if the files exist: `.music-studio/taste.md` and `.music-studio/config.toml` at the repository root. They beat the general advice here.
2. **Write a brief** in a few lines: mood, where it plays, loop length, BPM, key, and each part with its instrument and job (tune, answer, chords, arp, bass, beat, pad).
3. **Pick instruments** with `ms.py libs`. Prefer ones already downloaded. Download a missing one with `ms.py fetch <instrument>`. If it refuses because the download is over 200 MB, ask the person first.
4. **Read `references/composing.md`, then `references/song-format.md`.** Plan the form and one chord per bar before any notes. Write the bass and accompaniment first, the tune last.
5. **Write two takes** as two song files, `<name>-a.song.json` and `<name>-b.song.json`. They must differ in something a listener hears at once: the tune, and at least one of tempo, key, lead instrument or rhythm. Write them in a temporary folder, not in the repository.
6. **Check the notes:** `ms.py validate <file>`. Fix only what failed. At most 3 rounds per take.
7. **Build:** `ms.py build <file>` for each take. It renders, mixes, cuts the loop (or, for a song with `"loop": false`, lets it ring out and end), exports and checks the audio. Output goes to the project's `out_dir` (or next to the song file).
8. **Look** at the spectrogram picture the build names. A blank band or a hard vertical line at either edge means something is wrong.
9. **Report and stop:** where the two files are, what each take is in one line, what the checks said, and that nobody has listened yet. If the project keeps a music page or doc, add both takes to it with players.

## edit

1. Find the song file: `<name>.song.json` in the project's `out_dir`. Read it and `references/song-format.md`.
2. Make the change in a copy named as the next version (`teapot-garden-v2.song.json`). Never overwrite a version the person has heard.
3. A change of instrument only: change `instrument` in `parts`, leave the notes alone. A change of feel: read `references/composing.md` first.
4. `ms.py validate`, then `ms.py build`, then report as in gen step 9.

## Gotchas

- **Background music only, never sound effects.** Short UI sounds (taps, clicks, misses) made with this skill were rejected by ear (Ivan, 8 December 2026: "horrible for ui sfx"). Make those in code with Web Audio or take them from free CC0 packs instead.
- A note outside an instrument's range is silent. `validate` fails on it; never ignore that.
- Only libraries in `catalogue.toml` with an allowed licence may be used. Do not add a library without reading its licence file. Sonatina is deliberately absent: its licence forbids use in advertising.
- An instrument that is not in the catalogue can still be used as `"library:Path/File.sfz"`. Find them with `ms.py libs --remote <library> [word]`. Add the good ones to `catalogue.toml`.
- Stems, MIDI files and pictures stay in the temporary working folder. Only the audio and the song file go in the project.
- `sfizz` is no longer maintained upstream. If it stops working, see `references/rendering.md`.
- What each check means and its limits: `references/checks.md`.
