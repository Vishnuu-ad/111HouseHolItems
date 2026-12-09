# Link lookup service (Claude Sonnet 5.5)

Reads a shop link and returns `{ name, price, image }` so the page can fill in the details.

**The Anthropic API key is never stored in this repo or on the website.** It lives only as an
encrypted secret inside the deployed Worker. This folder contains code, no secrets.

## What it can and can't do
- Calls **only** `claude-sonnet-5-5` (hard-coded; callers cannot pick a model, prompt or token limit).
- Output capped at 500 tokens; page excerpt capped at ~16k characters (~5k tokens) per lookup.
- Only https links on an allow-list of shops (see `SHOP_HOSTS`), no IPs / internal addresses, redirects re-checked.
- Only the website in `ALLOWED_ORIGINS` can call it from a browser.
- Limits (edit in `wrangler.toml`): 300 lookups/day and 2,000,000 tokens/day in total,
  60/day and 6/minute per visitor. Fails closed if anything is missing.
- Kill switch: set `ENABLED = "false"` and redeploy (or delete the secret) to stop all spending instantly.

## One-time setup (you run these; the key is typed by you and never shown to anyone)
Needs a free Cloudflare account and Node.js.

```bash
cd worker
npx wrangler login
npx wrangler kv namespace create LIMITS     # copy the printed id into wrangler.toml
npx wrangler secret put ANTHROPIC_API_KEY   # paste the key at the hidden prompt
npx wrangler deploy                         # prints https://household-link-lookup.<you>.workers.dev
```
Then put that address in `firebase-config.js` as `window.LOOKUP_API`.

## Strongest safety net: spending cap at Anthropic
In the Anthropic Console create a **separate API key just for this**, in its **own workspace**, and set a
**monthly spend limit** on that workspace. Even in the worst case the loss is capped there.

## If a key is ever exposed
Revoke it in the Anthropic Console immediately and create a new one. Deleting it from git history is not enough.

## Tests (no network, fake key)
`node worker/test.mjs`
