# The checks and their limits

The checks say whether something is broken. They cannot say whether the music is nice. Only a person listening can.

## On the notes (`ms.py validate`)

| Line | Meaning | What to do |
|---|---|---|
| `FAIL` | The file is wrong: a note outside its section or the instrument's range, an unknown instrument, a chord it cannot read. | Fix it. Nothing renders until there are no fails. |
| `warn: ... strong-beat notes are chord notes` | The tune often lands on notes that are not in the bar's chord. | Move those notes to chord notes, or change the chord. |
| `warn: ... clashes with ...` | Two parts are a semitone apart on a strong beat. | Usually move one of them. Sometimes intended (a suspension that resolves). |
| `warn: overlaps the same pitch` | A note starts before the same note has ended in that part. | Usually nothing: the build ends the earlier note just before the new one, as a harp re-plucking a ringing string would. Shorten it yourself only if that is not what you meant. |
| `warn: only N% of notes are in the key` | Many accidentals, or the wrong key was declared. | Check the key and the chords. |

The last line gives bars, seconds per loop, notes per part, and the last and first chord, so you can see whether the end leads back to the start.

## On the audio (end of `ms.py build`)

| Line | Meaning |
|---|---|
| Part table | Each stem's peak and loudness. A peak at 0.0 means it clipped and was rendered again quieter. |
| `part X is silent although it has notes` | Missing sound files or notes out of range. The build stops. |
| `part X is turned up N dB` | The part is so sparse or soft (a few quiet hat taps, one bell) that reaching its job's loudness makes each note far louder than written. Give the part its own lower `lufs`: about the level the same instrument gets in a busier song, minus what the soft notes should lose. |
| `loudness ... true peak` | The finished loop against the target. A very dynamic track may land below the target because the peak limit wins. |
| `loop seam` | The step from the loop's last sample to its first, against the ordinary steps in the 10 ms around the join. The build cross-fades the last 50 ms into the audio that really came before the loop's start, so this should always pass; a warning means the restart will click. |
| `length` | The file's length against the length the notes imply. |
| `ending`, `ring-out` | Only for music that plays once. The file must end in silence, and the sound must already have died down when the final fade starts; if not, raise `mix.tail` or end on a shorter note. |
| `whole seconds are silent` | A gap in the music. |
| Spectrogram | A picture of the whole loop: time left to right, pitch bottom to top. Look at it. Empty bands, a blank stretch, or a bright vertical line at an edge are faults. |

## A second opinion from a listening model

Not set up yet. Meta's `audiobox-aesthetics` scores production quality from the audio alone and runs locally; it can compare two versions but must never be a pass mark. `ms.py score` is reserved for it. Do not send unreleased music to an online service without the person's word.
