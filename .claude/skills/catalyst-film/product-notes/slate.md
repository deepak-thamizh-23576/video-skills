# Catalyst Slate — prep note for the next film (2026-11-29)

Starting material only. **Nothing here is cleared for the script** until it is checked against the Slate docs, the live
console and the product team (`../WORKING-RULES.md` §3). Source: the catalyst-by-zoho Slate skill on this machine
(`~/.claude/plugins/cache/…/catalyst-slate/references/slate-basics.md`), not the docs.

## Candidate facts to verify
| Claim | Check |
|---|---|
| Slate is Catalyst's front-end hosting and replaces the legacy Web Client Hosting | docs wording; the docs' own term is "web applications" (AppSail = "web services") — never blur the two |
| Frameworks: Next.js, React (Vite / CRA), Vue, Angular, SvelteKit, Astro, SolidJS, Preact, static HTML | the docs' current list and logos the user can supply |
| Git-based: connect a GitHub / GitLab repo, auto build and deploy on push | which Git providers today (Bitbucket?), what the console shows |
| Preview deployments for branches | where a preview URL appears, and what it is called in the console |
| Custom domains, environment variables, SSR / ISR for Next.js | Production-only items? (domain mapping is Production-only for the rest of Catalyst) |
| URL: `<subdomain>.onslate.com` (`.eu`, `.in`, `.au`, `.ca` by data centre) | the console's real URL for the demo app |
| CLI: `catalyst slate:create`, `catalyst serve`, `catalyst deploy slate <name>` (Development), `--production` (Production) | test each command before it is shown; **check how Production deploys work in the console** (a note from the Going live rounds says the console may have no "deploy to Production" for Slate) |
| Slate apps call Functions cross-domain (absolute URL + auth token + authorised domain) | only if the film shows a backend call |

## Questions for the user before the script
1. Audience and format: YouTube tutorial with voice (like Going live) or a short launch film (like Data Streams LinkedIn)?
2. The one-sentence story: e.g. "push to Git, your front end is live", or "preview every branch before it goes live"?
3. Which demo app (a real repo with a believable UI), which framework, and which Git provider?

## Recording shot list (draft; finalise after the facts are checked)
Record each past its end state, at the same window size as before, emails visible only where they will be replaced.
1. The console's Slate page (empty state → **Start Exploring** / create an app).
2. Connect the Git repo and pick the framework; the build log running to "deployed".
3. The live app opening on its `onslate.com` URL (the real UI, not an empty page).
4. A code change pushed to a branch → its preview deployment and preview URL.
5. The change reaching the main deployment (merge/push) and the live app updating.
6. Optional: custom domain, environment variables, the CLI flow (`catalyst deploy slate …`) in a clean terminal.

## Carry over from the earlier films
Read `../PREFLIGHT.md` first. Reuse the Going live framed system (top-right logo, top-left "Slate" tag, still grid, no
grid inside boxes, console border that dims on focus, real recordings with one cursor and real clicks) or the Data
Streams LinkedIn white-mode kit, depending on the answer to question 1.
