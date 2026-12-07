---
name: rs
description: 'Run server: start the dead local server again and show it in the in-app browser.'
disable-model-invocation: true
---

Run server. A local server this chat was using has died, so the in-app browser shows nothing.

1. Pick the server: the one behind the address last open in the in-app browser, else the one last used in this chat, else the project's main one.
2. Start it. Its command is in `.claude/launch.json` when the project has that file (Claude app: `preview_start` with that name; other agents: run that command in the background). Otherwise use the project's dev command.
3. Reload the page that was open in the in-app browser.

Ask nothing. Reply with the address in one line.
