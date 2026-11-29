<h1 align="center">⛳ TeeTimeBooker</h1>

<p align="center">
  <b>A bot that books golf tee times the instant a course's online window opens.</b><br>
  Invite-only site: <a href="https://spicyteetimebooker.com">spicyteetimebooker.com</a>
</p>

<p align="center">
  <a href="https://github.com/wardcrazy01894/TeeTimeBooker/actions/workflows/ci.yml"><img alt="CI" src="https://github.com/wardcrazy01894/TeeTimeBooker/actions/workflows/ci.yml/badge.svg?branch=main"></a>
  <img alt="Python 3.15+" src="https://img.shields.io/badge/python-3.15%2B-3776AB?logo=python&logoColor=white">
  <img alt="Type-checked with mypy (strict)" src="https://img.shields.io/badge/mypy-strict-2A6DB2">
  <img alt="Linted with ruff" src="https://img.shields.io/badge/lint-ruff-D7FF64">
  <img alt="Hosted on Azure Container Apps" src="https://img.shields.io/badge/hosted%20on-Azure%20Container%20Apps-0078D4">
  <img alt="Platforms: ForeUP and TeeItUp" src="https://img.shields.io/badge/platforms-ForeUP%20%C2%B7%20TeeItUp-2E7D32">
</p>

<div align="center">

<!-- toc -->
[Status](#status) · [How it works](#how-it-works) · [Quick start](#quick-start) · [Website](#the-website) · [Architecture](#architecture) · [Hosting](#hosting) · [Security](#security-and-compliance) · [Docs](#documentation)
<!-- /toc -->

</div>

---

**Mangrove Bay Golf Course** (St. Petersburg, FL) releases its tee times at exactly 06:00
Eastern, 7 days ahead, and the good weekend mornings are gone within a second. TeeTimeBooker logs
in early, solves the CAPTCHAs ahead of time, and sends its booking request at the moment the
window opens. If it misses, a watcher keeps looking for cancellations and moves you to a better
time when one appears.

| | |
|---|---|
| 🏌️ **For golfers** | Sign in with Google, connect the course login you already have, pick the days and times you want. The bot does the rest and emails you what it booked |
| 🎯 **At the drop** | Login pre-warm, pre-solved CAPTCHAs, and a staggered pair of booking POSTs across 06:00:00 |
| 🔁 **After the drop** | A watcher every 10 minutes books cancellations and upgrades a held tee time to a better one |
| 🧩 **Platforms** | **ForeUP** (Mangrove Bay) and **TeeItUp** (e.g. Sydney R. Marovitz, Chicago Park District) |
| ☁️ **Hosting** | Azure Container Apps Jobs and a Container App, Cosmos DB, Key Vault, Bicep, about $12 a month |

## Status

> **Prod is live** (`dryRun=false`) on the multi-user tenant path at the
> latest infra tag `infra/v3.25.0` (2026-11-27). Release history:
> [docs/RELEASES.md](./docs/RELEASES.md).

| Environment | What runs |
|---|---|
| **Prod** | Booking jobs at 05:50 ET daily, the watcher every 10 minutes, the website. Real bookings |
| **Dev** | The same in dry-run, auto-deployed from `main`, watcher hourly. It never books |
| **Local** | The single-user TOML path (`teetime run` / `watch`), kept for course testing only. No Azure job can run it since MU-19 (2026-11-14) |

## How it works

**The 06:00 booking job** fires every morning at 05:50 ET.

```mermaid
flowchart LR
    A["05:50 ET<br/>job starts"] --> B["Log in,<br/>pre-solve CAPTCHAs"]
    B --> C["Busy-wait<br/>to 06:00:00"]
    C --> D{"Blind POSTs<br/>across T0"}
    D -- "one or more booked" --> E["Keep the best,<br/>cancel any extra"]
    D -- "none booked" --> F["Re-check reservations,<br/>one fresh search"]
    F --> G["Book the slot nearest<br/>the window midpoint"]
```

1. The run picks up the dates that open that morning (7 days ahead at Mangrove Bay).
2. It logs in and pre-solves CAPTCHAs during the wait, then busy-waits to T0.
3. At T0 it **blind-POSTs** the slots nearest the middle of your time window without waiting for
   a search: 2 POSTs, staggered `-369 / 0` ms across the open. It keeps the best booking and
   cancels any extra.
4. If neither books, it checks for an existing reservation and runs one fresh search.
5. A live reservation check before booking guards against double-booking, and the booking POST
   is never retried.

**The cancellation watcher** runs every 10 minutes, year-round. It books an open slot in your
window as soon as one appears (including a recovery if the 06:00 race missed) and upgrades a held
tee time to one closer to the middle of your window, until your booking cutoff (default 4 PM the
day before).

Each step in detail: [docs/RUNNING.md](./docs/RUNNING.md#how-a-run-works-in-detail). Settings and
the reasoning behind the stagger: [docs/CONFIGURATION.md](./docs/CONFIGURATION.md).
The engine design: [PLAN.md](./PLAN.md).

## Quick start

Prerequisites: Python 3.15+ and [`uv`](https://docs.astral.sh/uv/) (`brew install uv`). The demo
uses a fake in-process adapter, so no course account is needed.

```bash
git clone https://github.com/wardcrazy01894/TeeTimeBooker.git
cd TeeTimeBooker
uv sync
cp config/example.toml config/local.toml
cp .env.example .env && $EDITOR .env        # placeholder values are fine for the demo
set -a && source .env && set +a
uv run teetime run --config config/example.toml --dry-run true --use-fake-adapter
```

Real bookings, the watcher, the tenant jobs and Docker: [docs/RUNNING.md](./docs/RUNNING.md).
Tests and the pre-push hook: [docs/DEVELOPMENT.md](./docs/DEVELOPMENT.md).

## The website

Invite-only, Google sign-in. People bring their own course login (stored AES-GCM-encrypted),
pick up to 6 ranked (course, time window) options per date or per weekday, and the bot books for
every account at the drop. It works without JavaScript.

| Page | Who | What it is |
|------|-----|------------|
| `/` | Everyone | **Dashboard**: your dates for the next 21 days with status and booked tee time |
| `/dates` | Everyone | **Book a date**, skip or withdraw one, cancel a booked tee time |
| `/rules` | Everyone | **Weekly bookings**: standing rules, edit, deactivate, reactivate |
| `/history` | Everyone | **History**: your past dates from the last 365 days and what became of each |
| `/accounts` | Everyone | **Connected Courses**: connect a course login, default max price, refresh |
| `/me` | Everyone | **Your account**: your name and your own booking cutoff |
| `/feedback` | Everyone | **Report a bug** or **Request a course** |
| `/admin/users` | Operator | Invite, disable and enable people; one page per person |
| `/admin/upcoming` | Operator | **Upcoming tee times** across everyone, next 21 days |
| `/admin/bookings` | Operator | **Tee times used** per person, to charge by |

Every page in detail: [docs/WEB_APP.md](./docs/WEB_APP.md). Run it locally with
`uv run teetime web --port 8000` after setting the
[web settings](./docs/CONFIGURATION.md#web-settings).

## Architecture

```mermaid
flowchart TD
    subgraph site["Website"]
        web["teetime web<br/>(FastAPI)"]
    end
    subgraph jobs["Azure Container Apps Jobs"]
        run["tenant-run<br/>05:50 ET daily"]
        watch["tenant-watch<br/>every 10 min"]
    end
    store[("TenantStore<br/>(Cosmos)")]
    engine["Orchestrator / WatchOrchestrator<br/>unmodified, once per account"]
    adapter["CourseAdapter<br/>(ForeUP / TeeItUp)"]
    mail["ACS email"]

    web --> store
    web -- "one-login connect,<br/>refresh, cancel" --> adapter
    run --> store
    watch --> store
    run --> engine
    watch --> engine
    engine --> adapter
    run --> mail
    watch --> mail
    web -- "invitations,<br/>feedback" --> mail
```

Every subsystem is `Protocol`-typed; the orchestrators wire them together and nothing else crosses
subsystem boundaries. Each job execution is one check, with the cron loop outside. The single-user
TOML path runs the same engine with an in-memory store and a console notifier.

## Hosting

Azure Container Apps Jobs on UTC crons, a Container App for the site, Cosmos DB (free tier),
secrets in Key Vault, all in Bicep. CI deploys with OIDC, no client secret.

| | Dev | Prod |
|---|---|---|
| Deploy | Auto on merge to `main` | Manual approval, tagged `infra/vX.Y.Z` |
| Mode | Dry-run | Real bookings |
| Watcher | Hourly | Every 10 minutes |

- **Cost: about $12 a month** for both environments ($12.34 billed in October 2026): about $7
  for prod's always-warm web replica and $5 for the container registry. The jobs fit the free
  grant.
- **Cost killswitch:** at $50 of actual spend a Logic App disables and stops every job and stops
  the web apps; a $20 email-only budget is the early warning.

Design, cost breakdown and runbooks: [infra/AZURE_PLAN.md](./infra/AZURE_PLAN.md).

## Security and compliance

- **Secrets** come from env vars (Key Vault in Azure), never TOML; log handlers redact them,
  including exact registered literals such as decrypted passwords.
- **Course passwords** are AES-GCM-encrypted with an account-bound AAD; sign-in is invite-only.
- **Card data.** ForeUP: none handled (card on file at ForeUP). TeeItUp: card details go directly
  to `tr.gnsvc.com` (GolfNow payments), stored only in `.env` (gitignored), never in config or
  logs.
- **Player PII** is SHA-256-prefixed before any attempt-log write.
- **Anti-bot etiquette.** Honest User-Agent, ≥250 ms between requests, automatic 429 backoff. The
  one exception is the Mangrove Bay T0 burst: a handful of book POSTs staggered across a ~369 ms
  window, no slot POSTed twice, all but the best cancelled at once, still one booking per
  request. See [PLAN.md §12](./PLAN.md).

## Documentation

| Doc | Read it for |
|-----|-------------|
| [docs/RUNNING.md](./docs/RUNNING.md) | Every command: local demo, real bookings, watcher, tenant jobs, Docker |
| [docs/CONFIGURATION.md](./docs/CONFIGURATION.md) | TOML settings and every env var; start from `config/example.toml` |
| [docs/WEB_APP.md](./docs/WEB_APP.md) | The website page by page |
| [docs/DEVELOPMENT.md](./docs/DEVELOPMENT.md) | Tests, the pre-push hook, the manual integration suites |
| [docs/ROADMAP.md](./docs/ROADMAP.md) | Milestones and their status |
| [docs/RELEASES.md](./docs/RELEASES.md) | Every prod infra tag |
| [PLAN.md](./PLAN.md) | Engine design: state machine, DST math, etiquette |
| [MULTIUSER_PLAN.md](./MULTIUSER_PLAN.md) | The multi-user site design; as built: [docs/MULTIUSER_AS_BUILT.md](./docs/MULTIUSER_AS_BUILT.md) |
| [infra/AZURE_PLAN.md](./infra/AZURE_PLAN.md) | Azure hosting: Bicep, OIDC CI, costs, runbooks |
| [CLAUDE.md](./CLAUDE.md) | Contributor and agent notes: invariants, TDD, docs rules |
| [BACKLOG.md](./BACKLOG.md) | Future wants; shipped plans are in [docs/plans/](./docs/plans/) |

---

<p align="center"><sub>A Spicy Al Software Solution</sub></p>
