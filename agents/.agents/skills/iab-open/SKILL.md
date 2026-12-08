---
name: iab-open
description: 'Open a local HTML page or file in T3 Code''s in-app browser (iab) with all its images working. Use whenever Ivan asks to open, show or view a local file in iab, the in-app browser or the browser pane inside T3 Code.'
---

# Open a local file in T3 Code's in-app browser

T3 Code opens file links through a temporary asset link that only reaches the page's own folder and expires after about an hour. A page that loads `../` images shows them broken, and any page goes "Not Found" an hour later. The fix is to serve the file over a local web server and open its `http://127.0.0.1` address instead.

1. Run the helper with the file's absolute path:

   ```sh
   python3 ~/.agents/skills/iab-open/scripts/iab_url.py /absolute/path/to/page.html
   ```

   It prints one URL, ending in a changing `?v=` so the page always loads fresh. It reuses any running local `http.server` whose folder contains the file, including one another agent started. Otherwise it starts a new one at the file's git root (or its folder), on the first free port from 8765, detached so it keeps running after this thread ends.
2. **Always open a new tab: pass `reuseExistingTab: false` on every first open of a page.** Never pass another page's `tabId` and never leave the default: by default `preview_open` replaces the page in the current tab, and Ivan loses the page he was reading (he called that a crime, 8 December 2026). Reusing a `tabId` is only for reloading the same page after a change (step 3). Open it in the in-app browser with T3's `preview_open` tool (load it with ToolSearch if deferred), passing the URL's port and path as `target: {"kind": "environment-port", "port": <port>, "path": "/<path>"}`. If the tab reports it isn't visible, tell Ivan it's waiting in this thread's Browser panel. Never hand Ivan a file link or `file://` URL for iab.
3. **Reload after every change.** When you change a page (or an image it shows) that is already open in a tab, reload it before telling Ivan it is updated. Calling `preview_open` again with the same address only switches to the tab and keeps the old cached copy. Either run the helper again and `preview_open` its new URL on the same `tabId`, or run `location.reload()` with `preview_evaluate` on that tab. Then confirm the change is really on the page (for example, read the changed text or element with `preview_evaluate`) before you say so.
4. If an image is still missing, check that the page's paths stay inside the served folder.

Keep static files as files: this server only serves them, so don't copy pages or images to make them load. Use an inline `html_render` only for a quick snapshot in the chat.
