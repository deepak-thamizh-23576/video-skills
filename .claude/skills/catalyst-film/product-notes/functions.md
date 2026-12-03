# Catalyst Serverless Functions — product note (2026-12-02)

Sources: ~/catalyst-docs/content/en (SH = serverless/help/functions/, CLI = cli/v1/), the live console via the Catalyst
MCP (org default, Development), the ~/workspace prototype + PRDs, and a web scan of competitors and dev communities.
**Nothing is cleared for the script until the "Confirm" list is ticked** (`../WORKING-RULES.md` §3).

## What it is (docs words)
- "custom-built coding structures which contain the intense business logic of your application … invoke functions from the Catalyst servers when needed" (SH/introduction.md:15)
- Market words the docs use: "Function-as-a-Service (FaaS)", "automatically scale up or scale down depending on the load", "without concerning yourself with … server setup and management" (serverless/getting-started/*). The docs never say "cold start" or "auto-scaling".

## Types (live)
| Type | Job | Trigger | Run limit | Console test |
|---|---|---|---|---|
| Basic I/O | JSON in, JSON out | URL `/server/<name>/execute`, API Gateway, Circuits | 30 s, output ≤ 1 MB | ✓ |
| Advanced I/O | native HTTP (Express / Flask / servlet), routes | URL `/server/<name>/`, API Gateway | 30 s | ✗ |
| Event | async work on an event | Signals rule | 15 min | ✗ |
| Cron | periodic / one-time work | a Cron schedule (Cloud Scale Cron is deprecated → Job Scheduling cron) | 15 min | ✗ |
| Job | heavy work, no endpoint | a job in a Function Job Pool | 15 min | ✗ |
| Integration | backend for Zoho Cliq (ConvoKraft) | the Zoho service | — | niche, DC-limited — skip in film |
| Browser Logic | Playwright/Selenium | URL | — | belongs to SmartBrowz — skip or one mention |

## Runtimes (SH/stack.md)
Node.js 24, 22 (20 deprecated, 18 retiring 11 Dec 2026) · Python 3.13, 3.12, 3.11, 3.10 · Java 25, 21, 17, 11, 8.
Console code editor: **Node.js only**; Java/Python are created in the CLI or uploaded as a zip.

## Console (live)
Create (type, name, stack, template / SDK template / zip, memory) · Overview: Total Invocations, Invocation Errors,
Avg. Invocation Time, Time-Outs · Node editor (autocomplete, peek definition, dark mode) · Get Function URL · Test
(Basic I/O only) · Configuration: env vars (separate Dev/Prod values, encrypted), Allocated Memory 128/256 (default)/512 MB,
Triggers (API Gateway, Signals, Cron; enable/disable each) · Update bundle/memory/runtime (not name/type) · Security
Rules (methods + auth for I/O functions) · Production: functions arrive by deployment, can't be created there.
MCP sample: `invoke_url https://<project>-<org>.development.catalystserverless.com/server/<name>/`, `memory 256`, `stack node20`, `type applogic` (= Advanced I/O).

## CLI (docs commands)
`catalyst init` · `catalyst functions:add` · `catalyst functions:shell` (tests every type except Advanced I/O; live
watch; `--http` 8080, `--debug` 8000) · `catalyst serve` (Basic/Advanced I/O) · `catalyst deploy` /
`catalyst deploy --only functions:<name>` · `catalyst functions:config --memory 128MB <name>`. CLI 1.29.0 on this Mac.

## Logs
Logs page: Application logs (all types) + Access logs (HTTP types); filters Function, Log Level, Execution ID;
retention 7 days Dev / 14 days Prod; up to 5 min indexing delay. **APM: EOL 31 Mar 2027, no Python → keep out of the film.**

## Pricing
GB-second; 128 MB $0.000002/s, 256 MB $0.000004/s, 512 MB $0.000008/s; free tier 25k GB-seconds a month,
account-wide (billing/free-tier.md). Billing wording the user approved earlier: "based on the resources your
application uses … compute time, storage, requests, and other operations".

## Doc bugs found (give the user page · line · quote)
optimization.md prices in deprecated "Credits" (and 512 MB maths wrong) · type counts disagree (5 / 6 / 5) ·
job-functions.md lists Java 7 + Node 18 only · production-environment.md:67 old Basic I/O URL · browser-logic.md:130
Dev/Prod URLs swapped · stack.md:116 "main.js" for Python · functions-shell.md:145/169 `catalyst serve --http` under
shell options · basic-io.md:217 "event function" on Basic I/O page · pricing-calculations.md:86 "128 MB … 1 GB-Second"
· serverless/getting-started/introduction.md:17 "only … for the API calls" vs GB-second billing · Integration DC lists disagree.

## Prototype (~/workspace, NOT live)
Functions area = **Deploy from Repository** (GitHub/GitLab/Bitbucket, catalyst-config.json auto-fill, Auto Deploy
on push / after CI, staged build logs, drift review, Source/Status columns, read-only synced code). PRD: live
Functions have no Git integration today. Prototype code/log panels use SF Mono/Menlo → inject JetBrains Mono if captured.

## Market (late 2026)
Pain, by frequency: surprise bills · timeouts + background jobs needing a second product ("second deploy surface") ·
lock-in · cold starts · local testing/logs/IAM tab-hopping · complexity. Rivals split cron/queues/events into
separate products (Lambda + EventBridge/SQS; Vercel cron "legacy", no retry, Hobby daily; Netlify scheduled 30 s cap;
Supabase pg_cron). Trend: durable/background work for AI agents, MCP on serverless, active-CPU pricing, AI app
builders bundling a backend. Words: "API endpoint", "background job", "cron job", "scale to zero", "pay for what you
use", "no servers to manage", "surprise bill".

## Confirm with the user / console before the script
1. Cron functions today: created via Job Scheduling → Cron in the console? (Cloud Scale Cron deprecated.)
2. Job functions: console creation path (console type list omits Job) and Job Pool memory.
3. Concurrency: no number published; "429 instead of queuing" — say nothing numeric?
4. Deploy from GitHub (SH/introduction.md:51) — what is live today vs the prototype's Deploy from Repository?
5. Is Git deploy for functions releasing before the film? (Only then a chapter.)
6. Free tier 25k GB-seconds a month — OK to say on screen?
7. Logs page: where it lives in the console now (DevOps → Logs?) and which columns show.
8. Event functions: which Signals sources are live (Data Store insert? Stratus upload?).
