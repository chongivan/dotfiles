#!/usr/bin/env node
// ag-model-switch.mjs — Switch Antigravity model via CDP
// Zero dependencies — uses Node 24 native WebSocket + fetch
// Location: ~/.gemini/antigravity/scripts/ag-model-switch.mjs

const CDP_PORT = 9222;
const CDP_CALL_TIMEOUT = 10_000;
const CONTEXT_SETTLE_MS = 500;

// ─── DOM Selectors ─────────────────────────────────────────────────────────────
// AG model list items are <button> elements with this class fingerprint.
// The currently selected model has `bg-gray-` (without `hover:bg`) in className.
// The "current model" display button (top-level, different class) is excluded
// by checking for the `px-2 py-1` fingerprint.
const MODEL_ITEM_SELECTOR = 'button.cursor-pointer';
const MODEL_ITEM_CLASS_FP = 'px-2 py-1 flex w-full items-center justify-between';
const ACTIVE_CLASS_TOKEN = 'bg-gray-';
const INACTIVE_PREFIX = 'hover:bg';

// ─── Target Discovery ──────────────────────────────────────────────────────────

async function discoverTarget() {
  const res = await fetch(`http://127.0.0.1:${CDP_PORT}/json/list`);
  if (!res.ok) throw new Error(`CDP endpoint returned ${res.status}`);
  const pages = await res.json();

  // Prefer workbench page, exclude Launchpad and jetski-agent
  const target =
    pages.find(
      (t) =>
        t.type === 'page' &&
        t.webSocketDebuggerUrl &&
        !t.title?.includes('Launchpad') &&
        !t.url?.includes('workbench-jetski-agent') &&
        (t.url?.includes('workbench') ||
          t.title?.includes('Antigravity') ||
          t.title?.includes('Cascade')),
    ) ??
    pages.find(
      (t) =>
        t.webSocketDebuggerUrl &&
        (t.url?.includes('workbench') || t.title?.includes('Antigravity')),
    );

  if (!target?.webSocketDebuggerUrl) {
    throw new Error(
      'No Antigravity workbench page found. Is AG running with --remote-debugging-port?',
    );
  }

  return target.webSocketDebuggerUrl;
}

// ─── Minimal CDP Client ────────────────────────────────────────────────────────

class CdpClient {
  #ws = null;
  #id = 1;
  #pending = new Map();
  #contexts = [];

  async connect(wsUrl) {
    this.#ws = new WebSocket(wsUrl);

    await new Promise((resolve, reject) => {
      this.#ws.onopen = resolve;
      this.#ws.onerror = (e) => reject(new Error('WebSocket connection failed'));
    });

    this.#ws.onmessage = (ev) => {
      let data;
      try {
        data = JSON.parse(typeof ev.data === 'string' ? ev.data : ev.data.toString());
      } catch {
        return;
      }

      // Resolve pending calls
      if (data.id !== undefined && this.#pending.has(data.id)) {
        const { resolve, reject, timer } = this.#pending.get(data.id);
        clearTimeout(timer);
        this.#pending.delete(data.id);
        if (data.error) reject(new Error(data.error.message || JSON.stringify(data.error)));
        else resolve(data.result);
      }

      // Track execution contexts
      if (data.method === 'Runtime.executionContextCreated') {
        this.#contexts.push(data.params.context);
      }
      if (data.method === 'Runtime.executionContextDestroyed') {
        const idx = this.#contexts.findIndex(
          (c) => c.id === data.params.executionContextId,
        );
        if (idx !== -1) this.#contexts.splice(idx, 1);
      }
    };
  }

  call(method, params = {}) {
    if (!this.#ws || this.#ws.readyState !== WebSocket.OPEN) {
      return Promise.reject(new Error('WebSocket is not connected'));
    }

    return new Promise((resolve, reject) => {
      const id = this.#id++;
      const timer = setTimeout(() => {
        this.#pending.delete(id);
        reject(new Error(`Timeout calling ${method}`));
      }, CDP_CALL_TIMEOUT);

      this.#pending.set(id, { resolve, reject, timer });
      this.#ws.send(JSON.stringify({ id, method, params }));
    });
  }

  /** Find the best execution context for model DOM operations. */
  getBestContextId() {
    // Prefer cascade-panel context
    const cascade = this.#contexts.find((c) => c.url?.includes('cascade-panel'));
    if (cascade) return cascade.id;
    // Fallback: Extension context
    const ext = this.#contexts.find((c) => c.name?.includes('Extension'));
    if (ext) return ext.id;
    // Fallback: first available
    return this.#contexts.length > 0 ? this.#contexts[0].id : undefined;
  }

  /** Run Runtime.evaluate in the best context. Returns the JS value. */
  async evaluate(expression, { awaitPromise = true } = {}) {
    const contextId = this.getBestContextId();
    const params = { expression, returnByValue: true, awaitPromise };
    if (contextId !== undefined) params.contextId = contextId;

    const res = await this.call('Runtime.evaluate', params);

    // Check for JS exceptions
    if (res?.exceptionDetails) {
      const msg =
        res.exceptionDetails.exception?.description ||
        res.exceptionDetails.text ||
        'Runtime.evaluate threw an exception';
      throw new Error(msg);
    }

    return res?.result?.value;
  }

  disconnect() {
    if (this.#ws) {
      for (const { reject, timer } of this.#pending.values()) {
        clearTimeout(timer);
        reject(new Error('Disconnected'));
      }
      this.#pending.clear();
      this.#ws.close();
      this.#ws = null;
    }
  }
}

// ─── Model Operations ──────────────────────────────────────────────────────────

/** Clean model text: strip trailing "New" badge. */
function cleanModelText(raw) {
  return (raw || '').trim().replace(/New$/, '').trim();
}

/** Build the JS expression to list all models from the DOM. */
function buildListModelsExpr() {
  return `(() => {
    const MODEL_SELECTOR = '${MODEL_ITEM_SELECTOR}';
    const CLASS_FP = '${MODEL_ITEM_CLASS_FP}';

    const items = Array.from(document.querySelectorAll(MODEL_SELECTOR))
      .filter(el => el.className.includes(CLASS_FP));

    return items.map(el => ({
      text: (el.textContent || '').trim().replace(/New$/, '').trim(),
      cls: el.className
    }));
  })()`;
}

/** Get list of available models from Antigravity UI. */
async function getModels(cdp) {
  const items = await cdp.evaluate(buildListModelsExpr(), { awaitPromise: false });
  if (!Array.isArray(items)) return [];
  // Deduplicate
  const seen = new Set();
  return items
    .map((i) => i.text)
    .filter((t) => {
      if (!t || seen.has(t)) return false;
      seen.add(t);
      return true;
    });
}

/** Get currently selected model. */
async function getCurrentModel(cdp) {
  const items = await cdp.evaluate(buildListModelsExpr(), { awaitPromise: false });
  if (!Array.isArray(items)) return null;

  const active = items.find((i) => {
    const cls = i.cls || '';
    // Has bg-gray- but NOT as a hover: variant
    const parts = cls.split(/\s+/);
    return parts.some((c) => c.includes('bg-gray-') && !c.startsWith('hover:bg'));
  });

  return active ? cleanModelText(active.text) : null;
}

/** Switch to a specific model by name. Returns { ok, model, error, ... } */
async function setModel(cdp, modelName) {
  const safeModel = JSON.stringify(modelName);

  const expression = `(async () => {
    const MODEL_SELECTOR = '${MODEL_ITEM_SELECTOR}';
    const CLASS_FP = '${MODEL_ITEM_CLASS_FP}';
    const ACTIVE_TOKEN = '${ACTIVE_CLASS_TOKEN}';
    const INACTIVE_PFX = '${INACTIVE_PREFIX}';
    const targetModel = ${safeModel};

    const items = Array.from(document.querySelectorAll(MODEL_SELECTOR))
      .filter(el => el.className.includes(CLASS_FP));

    if (items.length === 0) {
      return { ok: false, error: 'Model list not found in DOM. The model panel may not be visible.' };
    }

    const clean = (el) => (el.textContent || '').trim().replace(/New$/, '').trim();

    // Exact match (case-insensitive)
    let target = items.find(el => clean(el).toLowerCase() === targetModel.toLowerCase());

    // Fuzzy match: substring in either direction
    if (!target) {
      target = items.find(el => {
        const t = clean(el).toLowerCase();
        const m = targetModel.toLowerCase();
        return t.includes(m) || m.includes(t);
      });
    }

    if (!target) {
      const available = items.map(el => clean(el)).join(', ');
      return { ok: false, error: 'Model "' + targetModel + '" not found. Available: ' + available };
    }

    const name = clean(target);

    // Already selected?
    const isActive = (el) => {
      const parts = el.className.split(/\\s+/);
      return parts.some(c => c.includes(ACTIVE_TOKEN) && !c.startsWith(INACTIVE_PFX));
    };

    if (isActive(target)) {
      return { ok: true, model: name, alreadySelected: true };
    }

    // Click to select
    target.click();
    await new Promise(r => setTimeout(r, 600));

    // Verify
    const updated = Array.from(document.querySelectorAll(MODEL_SELECTOR))
      .filter(el => el.className.includes(CLASS_FP));
    const selected = updated.find(el => {
      const t = clean(el).toLowerCase();
      return (t === name.toLowerCase()) && isActive(el);
    });

    if (selected) {
      return { ok: true, model: clean(selected), verified: true };
    }

    return { ok: true, model: name, verified: false };
  })()`;

  return await cdp.evaluate(expression);
}

// ─── Main ──────────────────────────────────────────────────────────────────────

async function main() {
  const args = process.argv.slice(2);

  if (args.length === 0 || args.includes('--help') || args.includes('-h')) {
    console.log(`ag-model-switch — Switch Antigravity model via CDP

Usage:
  ag-model-switch <model-name>    Switch to the specified model
  ag-model-switch --list          List available models
  ag-model-switch --current       Show currently selected model
  ag-model-switch --help          Show this help

Examples:
  ag-model-switch "Claude Sonnet 4.6 (Thinking)"
  ag-model-switch "Gemini 3 Flash"
  ag-model-switch --list`);
    process.exit(args.length === 0 ? 1 : 0);
  }

  const isList = args.includes('--list');
  const isCurrent = args.includes('--current');
  const modelName = !isList && !isCurrent ? args.join(' ') : null;

  // Discover CDP target
  let wsUrl;
  try {
    wsUrl = await discoverTarget();
  } catch (err) {
    console.error(`ERROR: ${err.message}`);
    process.exit(1);
  }

  const cdp = new CdpClient();

  try {
    await cdp.connect(wsUrl);
    await cdp.call('Runtime.enable', {});

    // Wait for execution contexts to populate
    await new Promise((r) => setTimeout(r, CONTEXT_SETTLE_MS));

    if (isList) {
      const models = await getModels(cdp);
      const current = await getCurrentModel(cdp);
      if (models.length === 0) {
        console.error('FAIL: No models found in Antigravity UI.');
        process.exit(1);
      }
      for (const m of models) {
        const marker = m === current ? ' ← current' : '';
        console.log(`  ${m}${marker}`);
      }
      process.exit(0);
    }

    if (isCurrent) {
      const current = await getCurrentModel(cdp);
      if (current) {
        console.log(current);
      } else {
        console.error('FAIL: Could not detect current model.');
        process.exit(1);
      }
      process.exit(0);
    }

    // Switch model
    const result = await setModel(cdp, modelName);

    if (!result || !result.ok) {
      console.error(`FAIL: ${result?.error || 'Unknown error'}`);
      process.exit(1);
    }

    if (result.alreadySelected) {
      console.log(`OK: Already on ${result.model}`);
    } else if (result.verified) {
      console.log(`OK: Switched to ${result.model}`);
    } else {
      console.log(`OK: Clicked ${result.model} (unverified)`);
    }

    process.exit(0);
  } catch (err) {
    console.error(`ERROR: ${err.message}`);
    process.exit(1);
  } finally {
    cdp.disconnect();
  }
}

main();
