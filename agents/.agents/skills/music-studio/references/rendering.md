# Rendering

`ms.py build` does all of this. Read this only to fix or change the build.

## What build does

1. Writes one MIDI file per part, the whole loop three times in a row.
2. Plays each part alone into its own sound file (a "stem"), dry, at 48 kHz:
   - SoundFont parts: `fluidsynth -ni -q -r 48000 -R 0 -C 0 -g 0.5 -O s24 -T wav -F part.wav font.sf3 part.mid`. `-R 0 -C 0` turn off FluidSynth's own reverb and chorus.
   - SFZ parts: `sfizz_render --sfz inst.sfz --midi part.mid --wav part.wav --samplerate 48000 --quality 3 --polyphony 256 --use-eot`.
3. Checks each stem's peak. sfizz writes 16-bit files and clips without warning, so a stem near full scale is rendered again quieter (MIDI volume, controller 7).
4. Measures each stem's loudness over the middle pass and sets it to the part's target.
5. If the song asks for echo (`mix.echo`), adds beat-timed repeats to every part except bass and beat (ffmpeg `aecho`, up to six taps). Then adds one room reverb to the sum with ffmpeg (`afir` and `assets/room-48k.wav`, a synthetic room made for this skill).
6. Cuts the middle pass on exact sample numbers, so the loop length matches the notes to the sample. The last 50 ms are cross-faded into the 50 ms that came just before the loop's start in the render. Players pick different recordings of the same note on each pass, so without this the end would not flow into the start and the restart could click.
   A song with `"loop": false` is rendered as one pass instead: nothing is cut, the file runs `mix.tail` seconds past the last bar so the last notes ring out, and its last 2 seconds fade to silence. (`sfizz_render` stops at the last MIDI event and ignores a later end-of-track mark, so the MIDI file carries a dummy volume event at the end of the tail.)
7. Applies one fixed gain to reach the loudness target (default -20 LUFS, never above -1 dBTP). Never use ffmpeg's `loudnorm` here: it changes the gain over time and the loop's end would not match its start.
8. Exports. Default `.m4a` (AAC 96 kbit/s). A project can ask for `opus` or `wav` in `.music-studio/config.toml`.

## Project settings

`<repo>/.music-studio/config.toml`, all optional:

```toml
out_dir = "assets/music"     # relative to the repository root
lufs = -20                   # loudness target
formats = ["m4a"]            # any of "m4a", "opus", "wav"
aac_kbps = 96
```

## Shared folder

`~/.local/share/music-studio/` (override with `MUSIC_STUDIO_HOME`), never in git:

- `libs/<library>/` downloaded instruments
- `bin/sfizz_render` the SFZ player
- `cache/` library file lists

## sfizz

The project was archived in June 2026; the last release is 1.2.3 and its Mac download is Intel-only. `ms.py doctor` says which build is installed. To build it from source for Apple silicon (takes a few minutes):

```bash
git clone --depth 1 --branch 1.2.3 --recurse-submodules --shallow-submodules https://github.com/sfztools/sfizz.git
# sfizz 1.2.3 predates Apple silicon builds; two fixes are needed (done on 5 December 2026, macOS 26, Xcode clang):
# 1. in sfizz/cmake/SfizzConfig.cmake change   elseif(PROJECT_SYSTEM_PROCESSOR MATCHES "(arm.*)")
#    to   elseif(PROJECT_SYSTEM_PROCESSOR MATCHES "(arm.*)" AND NOT APPLE)      (it adds 32-bit ARM flags otherwise)
# 2. pass the -Wno-... flag below, or newer clang refuses a bundled header
cmake -S sfizz -B sfizz/build -G Ninja -DCMAKE_BUILD_TYPE=Release -DCMAKE_OSX_ARCHITECTURES=arm64 -DSFIZZ_JACK=OFF -DSFIZZ_RENDER=ON -DSFIZZ_SHARED=OFF -DCMAKE_POLICY_VERSION_MINIMUM=3.5 -DCMAKE_CXX_FLAGS="-Wno-missing-template-arg-list-after-template-kw"
cmake --build sfizz/build --target sfizz_render
cp sfizz/build/library/bin/sfizz_render ~/.local/share/music-studio/bin/
```

If sfizz cannot be made to run, every SFZ part can fall back to the same instrument in `musescore-general` (General MIDI), at lower quality.

## Looping in a browser or game

AAC files carry a little silence at each end, and `<audio loop>` can leave a small gap in some browsers. For a gapless loop in a game, decode the file and loop it with the Web Audio API (`AudioBufferSourceNode.loop = true`), or export `opus` or `wav`. This is the game's decision, not the skill's.
