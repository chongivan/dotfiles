---
name: svg-optimize
description: >
  optimize SVG files for web — strip Inkscape metadata, run SVGO, verify output
---

# svg-optimize

Converted from Antigravity global workflow `svg-optimize.md`. Follow these instructions when the user invokes /svg-optimize or asks for this workflow. Ignore Antigravity-only markers such as `// turbo-all` when running outside Antigravity.


// turbo-all

## When to Use

- After exporting SVGs from Inkscape (or any editor that adds metadata)
- Before deploying SVG assets to production (favicons, icons, illustrations)
- When an SVG file feels bloated or contains `inkscape:`, `sodipodi:` attributes

## Step 0 — Ensure Config Exists

Check if the shared SVGO config file exists:

```bash
ls ~/.config/svgo/svgo.config.mjs 2>/dev/null
```

If it **does NOT exist**, create it:

```bash
mkdir -p ~/.config/svgo && cat > ~/.config/svgo/svgo.config.mjs << 'EOF'
export default {
  multipass: true,
  plugins: [
    {
      name: 'preset-default',
    },
    {
      name: 'removeAttrs',
      params: {
        attrs: [
          'inkscape:.*',
          'sodipodi:.*',
          'xml:space',
          'inkscape:label',
          'inkscape:version',
          'inkscape:export-filename',
          'inkscape:export-xdpi',
          'inkscape:export-ydpi',
        ],
      },
    },
    {
      name: 'removeElementsByAttr',
      params: {
        id: ['namedview1', 'defs1'],
      },
    },
    'removeDimensions',
  ],
};
EOF
```

If it **already exists**, skip to Step 1.

**What this config does:**
- `preset-default` — all standard optimizations (viewBox and title preserved by default in SVGO v4)
- `removeAttrs` — strips Inkscape/sodipodi namespace attributes
- `removeElementsByAttr` — removes empty `<namedview>` and `<defs>`
- `removeDimensions` — strips `width`/`height` in mm/px (let HTML control size)
- `multipass` — runs multiple optimization passes for maximum reduction

This config is **general-purpose** — it works for any Inkscape-exported SVG, not just a specific file.

## Step 1 — Identify Target SVG(s)

If the user didn't specify a file, ask:
> Which SVG file(s) do you want to optimize? Provide a path or glob pattern.

Once identified, show current file size(s):
```bash
ls -lh <file.svg>
```

## Step 2 — Pre-Optimization Audit

Inspect the SVG for common issues. Run:
```bash
head -20 <file.svg>
```

Check and report:
```
📊 SVG Audit: <filename>

| Check                    | Status |
|--------------------------|--------|
| Has viewBox              | ✅/❌  |
| Has width/height in mm   | ✅ (strip) / ❌ (clean) |
| Inkscape metadata        | ✅ (strip) / ❌ (clean) |
| sodipodi attributes      | ✅ (strip) / ❌ (clean) |
| xml:space="preserve"     | ✅ (strip) / ❌ (clean) |
| Empty <defs>             | ✅ (strip) / ❌ (clean) |
| File size                | XX KB |
```

If the SVG has **no viewBox**, STOP and warn the user — optimization will break scaling.

## Step 3 — Run SVGO

> **`npx` is mise-managed.** Use the PATH prefix from the `mise` skill (`skills/mise/SKILL.md`).

```bash
PATH="$HOME/.local/share/mise/installs/node/24.13.1/bin:$PATH" npx -y svgo@latest <input>.svg -o <input>.min.svg --config ~/.config/svgo/svgo.config.mjs
```

### Output naming convention

The original file is **NEVER modified, renamed, or moved**. It stays exactly as-is.

The optimized output uses the `.min.svg` suffix (consistent with `.min.js` / `.min.css`):

```
favicon.svg          → favicon.min.svg
sunny-logo.svg       → sunny-logo.min.svg
icon-arrow-down.svg  → icon-arrow-down.min.svg
```

The `.min.svg` file is placed in the **same directory** as the original, unless the user specifies a different output path.

## Step 4 — Post-Optimization Verification

After SVGO runs:

1. **Show size comparison:**
```bash
echo "Before:" && ls -lh <input>.svg && echo "After:" && ls -lh <input>.min.svg
```

2. **Verify viewBox preserved:**
```bash
grep -o 'viewBox="[^"]*"' <input>.min.svg
```

3. **Check for leftover metadata:**
```bash
grep -c 'inkscape:\|sodipodi:\|xml:space' <input>.min.svg
```

4. **If count > 0**, identify and patch the leftovers:
```bash
# Show what's left
grep -n 'inkscape:\|sodipodi:\|xml:space' <input>.min.svg

# Patch xml:space (known SVGO v4 miss)
sed -i '' 's/ xml:space="preserve"//' <input>.min.svg

# Re-verify — must be 0
grep -c 'inkscape:\|sodipodi:\|xml:space' <input>.min.svg
```

5. **Report:**
```
✅ SVG Optimized: <filename>

| Metric          | Before  | After   | Savings |
|-----------------|---------|---------|---------|
| File size       | XX KB   | XX KB   | XX%     |
| viewBox         | ✅      | ✅      | —       |
| Inkscape junk   | XX attrs | 0      | 🧹      |
| width/height    | mm/px   | removed | 🧹      |
```

6. **If the SVG is used on a webpage**, remind the user to visually verify it still renders correctly at the target size.

## Step 5 — Deploy (optional)

If the user wants to replace an existing production SVG:

1. Show the target path
2. Ask for confirmation
3. Copy the optimized file to the target

```bash
cp <input>.min.svg <target-path>
```

---

## Important Rules

1. **NEVER touch the original file** — do not modify, rename, move, or overwrite the source SVG. It stays exactly as-is, untouched.
2. **NEVER remove viewBox** — this is the #1 cause of broken SVGs
3. **NEVER auto-run the copy/deploy step** — always ask first (set `SafeToAutoRun` to `false`)
4. **NEVER use inline JSON for --config** — always reference the config file at `~/.config/svgo/svgo.config.mjs`
5. **Always output to `.min.svg`** — the optimized file gets the `.min.svg` suffix, never overwrites the original
6. **Always show before/after sizes** — the user should see the savings
7. **Always verify the output** — grep for leftover metadata, patch with sed if needed, re-verify
8. **Use `npx -y svgo@latest`** — no global install, always latest version
