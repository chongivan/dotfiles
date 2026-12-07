# The song file

One JSON file per song: `<name>.song.json`. Every note has a fixed place (bar and slot), so nothing depends on adding up earlier note lengths.

```json
{
  "title": "Teapot Garden",
  "bpm": 96,
  "meter": [4, 4],
  "key": "G major",
  "grid": 4,
  "mix": {"reverb": 0.28},
  "parts": {
    "tune":  {"instrument": "celesta",   "job": "tune"},
    "flute": {"instrument": "flute",     "job": "answer"},
    "pluck": {"instrument": "pizzicato", "job": "chords"},
    "harp":  {"instrument": "harp",      "job": "arp"},
    "bass":  {"instrument": "bass",      "job": "bass"},
    "drums": {"instrument": "brush-kit", "job": "beat", "lufs": -33}
  },
  "sections": {
    "A": {
      "bars": 8,
      "chords": ["G", "Em", "C", "D", "G", "Em", "Am", "D"],
      "notes": {
        "tune":  [[1, 0, 4, "D5", 72], [1, 4, 4, "G5", 66], [1, 8, 8, "B5", 70]],
        "bass":  [[1, 0, 7, "G2", 78], [1, 8, 7, "D3", 64]],
        "drums": [[1, 0, 1, "kick", 50], [1, 4, 1, "hat", 24], [1, 8, 1, "rim", 30]]
      }
    }
  },
  "form": ["A", "B", "A2"]
}
```

## Fields

| Field | Meaning |
|---|---|
| `bpm` | Quarter notes per minute, 40 to 220. |
| `meter` | `[4, 4]`, `[3, 4]`, `[6, 8]`. |
| `key` | `"G major"`, `"E minor"`, `"Bb major"`, `"F# minor"`. |
| `grid` | Slots per quarter note. `4` gives 16 slots in a 4/4 bar. Use `3` or `12` for a rocking, triplet feel. |
| `loop` | Optional. `false` for music that plays once (a jingle, an ending). Default `true`: the whole form is a seamless loop. |
| `mix.tail` | Optional, only with `"loop": false`. Seconds after the last bar for the last notes to ring out, 1 to 12. Default 4. The last 2 seconds fade to silence. |
| `mix.reverb` | Optional. How much room around the instruments, 0 to 0.5. Default 0.28. Higher sounds farther away and softer-edged. |
| `mix.echo` | Optional. Repeats of the music in time with the beat, each quieter than the last, 0 to 0.5. Default 0 (none). 0.05 to 0.1 is a faint shimmer; 0.2 and up is a clear echo, for water, caves, night. Bass and beat parts are never echoed. |
| `mix.echo_beats` | Optional. Time between repeats, in quarter notes. Default 0.75 (falls between the beats, so it adds motion). 0.5 or 1 lands on the beat. |
| `mix.echo_feedback` | Optional. How much of each repeat carries into the next, 0 to 0.7. Default 0.3. |
| `parts` | Each part has an `instrument` (a catalogue name from `ms.py libs`, or `"library:File.sfz"`) and a `job`. |
| `job` | `tune`, `answer`, `chords`, `arp`, `bass`, `beat` or `pad`. It sets how loud the part sits in the mix. |
| `lufs` | Optional per part: its loudness, to override the job's default. Lower is quieter. Defaults: tune -25, answer -29, bass -30, arp -31, beat -31, pad -32, chords -33. The loudness is measured only while the part plays, so a part with a few soft notes needs a much lower number (-55 to -65) or each note comes out loud. |
| `sections` | Named blocks. Each has `bars`, one chord per bar in `chords`, and `notes` per part. |
| `form` | The order sections play in. The whole form is one loop. A section may appear more than once. |

## A note

`[bar, slot, length, pitch, loudness]`

- `bar`: 1 is the section's first bar.
- `slot`: 0 is the start of the bar. With `grid` 4 in 4/4, the beats are slots 0, 4, 8, 12.
- `length`: in slots. It must end inside the section.
- `pitch`: a name such as `D5`, `F#4`, `Bb3`. Middle C is `C4`. For a drum part, a drum name: `kick`, `rim`, `snare`, `hat`, `openhat`, `pedalhat`, `ride`, `crash`, `shaker`, `tambourine`, `triangle`, `woodblock`, `claves`, `cabasa`, `clap`, `lowtom`, `hightom`.
- `loudness`: 1 to 127. Soft 25 to 45, medium 50 to 75, strong 80 to 100. Quiet background music rarely needs more than 85. Accent the first beat a little; give repeated notes slightly different values so they do not sound like a machine.

A chord is several notes at the same bar and slot.

## Chords

`G`, `Em`, `D7`, `Cmaj7`, `Am7`, `Dsus4`, `D7sus4`, `Asus2`, `Bdim`, `C6`, `Gadd9`, `F#m`, `Bb`, and a bass note after a slash (`C/E`). One per bar. They are not played; they let `validate` check the tune against the harmony, so they must be the chords the parts really play.

## What validate refuses

Unknown instrument or section, a bar or slot outside the section, a note running past the end of its section, a pitch the instrument cannot play, a chord it cannot read, a chord count that does not match the bar count. It never repairs anything; fix the file and run it again.

It warns, without failing, about: a tune whose strong-beat notes are mostly not chord notes, two parts a semitone apart on a strong beat, the same pitch overlapping itself, a part with no notes, and many notes outside the key.
