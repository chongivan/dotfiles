# Composing a loop

General advice. A project's `.music-studio/taste.md` beats anything here.

## Order of work

1. **Brief.** Mood, where it plays, how long the loop is, BPM, key, parts.
2. **Length.** Bars = seconds x BPM / 60 / beats per bar. Round to 16, 24 or 32 bars. Background loops of 60 to 100 seconds repeat without annoying.
3. **Form.** Sections of 8 bars. Good shapes: A B A2, or A A2 B A3. A2 is A with something changed (an extra part, a higher ending), never a plain copy.
4. **Chords.** One per bar, written down before any notes. Plain chords from the key. End each 8 bars either open (on the fifth chord, for example D in G major) or closed (on the home chord).
5. **Accompaniment.** Bass first, then the pattern parts (harp, plucked chords), then a light beat.
6. **Tune last**, fitted to the chords.
7. **A second, quieter voice** that answers in the gaps of the tune or holds long notes under it.

## The tune

- Mostly steps. After a jump, step back the other way.
- One highest note per 8 bars, and not in the first bar.
- On beats 1 and 3, use a note of that bar's chord. Passing notes go between.
- Leave a breath at the end of each 4 bars: a long note or a rest.
- Reuse a short idea: say it, repeat it, change it, finish it. A tune that never repeats is not remembered.
- Keep it within about an octave and a half, in the middle of the instrument's range.

## Calm background music

- 60 to 100 BPM. Few chords. Repeating patterns under a simple tune.
- "Relaxed but moving": a slow tune in long notes over a quick, soft pattern (running harp, ticks four to a beat, a light bass). The top stays slow; the motion is underneath.
- Soft instruments for the tune: flute, celesta, vibraphone, ocarina. Hard, bright attacks tire the ear on repeat.
- Drums stay light: brushes, a soft kick, ticks. Leave them out of the quietest section.
- Water in the scene: mallets (vibraphone, marimba), harp ripples, a bigger room (`mix.reverb` 0.35 to 0.45) and a clear echo (`mix.echo` 0.15 to 0.25).
- Night or sleep: slower, lower, fewer notes, a rocking triplet grid.

## Making it loop

- The last chord must lead back to the first (the fifth chord of the key leads home).
- Keep the last half-bar light: no big new note right before the restart.
- Do not open bar 1 with the loudest hit of the piece.
- No note may be held across the end. `validate` refuses it.
- The build renders the loop three times and keeps the middle one, so echoes and ringing notes wrap around correctly. You do nothing for that.

## Music that plays once

A jingle, a win phrase, an ending: set `"loop": false` in the song file.

- End on the home chord, tune on the home note, with one long last note. Nothing has to lead back.
- A short one (under 15 seconds) is one idea: a rise and a landing. No sections, no development.
- A last soft low note or a rolled chord after the tune lands makes it sound finished.
- The build lets the last notes ring out and fades to silence. Give ringing instruments (bells, harp, vibraphone) a longer `mix.tail`.

## Parts and their jobs

| Job | What it plays | Typical range |
|---|---|---|
| tune | The melody | C5 to C6 |
| answer | Replies in the tune's gaps, or long notes under it | G4 to G5 |
| chords | Short plucked chords, often off the beat | G3 to E4 |
| arp | A running pattern through the chord notes | C4 to C6 |
| pad | Long held chord notes, very quiet | G3 to D5 |
| bass | Root on beat 1, fifth or root again mid-bar | E2 to E3 |
| beat | Kick, ticks, a rim or brush | drum names |

Two parts should not sit in the same range doing the same thing. If the mix would be crowded, remove a part instead of turning it down.

## Two takes

`gen` makes two. Make them different enough that the choice is easy: for example one flute tune at 72 BPM over a running harp, and one celesta tune at 92 BPM with plucked chords. Same brief, different answer.

## Revising

After `validate`, fix only what it reported, as a musical change ("bars 5 to 6: the tune sits on F against a G chord; move it to G"). Three rounds at most. If it still warns, keep the version with the fewest warnings and say so in the report.
