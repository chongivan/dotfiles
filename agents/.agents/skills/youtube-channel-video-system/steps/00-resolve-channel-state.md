# Step 00: Resolve Channel State

Purpose: decide whether this request should use an existing Channel Bible, create missing channel docs, or continue an episode phase.

## Inputs

- Current workspace path.
- User's topic or requested action.
- Any mentioned channel folder, episode folder, examples, references, or existing artifacts.

## Do

1. Find the nearest likely channel root.
   - Prefer the current workspace if it has `index.html`, `00_channel_intake/`, `01_channel_bible/`, `02_episodes/`, `marketing/youtube/`, `examples/`, or existing video artifacts.
   - If ambiguous, choose the current workspace and state the assumption.
2. Check whether `01_channel_bible/index.html` exists.
3. Check required Channel Bible files from `references/channel-bible-schema.md`.
4. Classify channel state:
   - `ready`: core bible files exist and are usable.
   - `partial`: some bible files exist but key docs are missing.
   - `empty`: no channel bible exists.
5. If an episode folder exists, identify the earliest missing episode phase.
6. Decide next step:
   - `ready + new video`: create episode brief and read bible.
   - `ready + existing video`: continue earliest missing episode phase.
   - `partial`: create or repair missing Channel Bible docs.
   - `empty`: create/use `00_channel_intake/`, ask for or ingest references, then create Channel Bible.

## Output

Create or update `00_channel_state.html` in the channel root or episode folder. Link it from the nearest `index.html`.

Include:

- detected channel root
- detected state: `ready`, `partial`, or `empty`
- existing bible files
- missing bible files
- existing episode files if relevant
- recommended next step
- assumptions

## Completion Criteria

- Channel root is identified.
- Channel bible state is explicit.
- Next step is unambiguous.
- `00_channel_state.html` exists and is linked.
