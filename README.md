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

<p align="center">
  <a href="#how-it-works">How it works</a> ·
  <a href="#quick-start">Quick start</a> ·
  <a href="#multi-user-web-app">Web app</a> ·
  <a href="#azure-hosting">Azure</a> ·
  <a href="#development">Development</a> ·
  <a href="#documentation">Docs</a>
</p>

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

<!-- toc -->
## Contents

- [Status](#status)
- [How it works](#how-it-works)
- [Quick start](#quick-start)
- [Configuration](#configuration)
- [Running](#running)
  - [Local demo (no ForeUP credentials needed)](#local-demo-no-foreup-credentials-needed)
  - [Real bookings](#real-bookings)
  - [Cancellation watch (one-shot)](#cancellation-watch-one-shot)
- [Multi-user web app](#multi-user-web-app)
  - [Pages](#pages)
  - [The ranked form](#the-ranked-form)
  - [How the site behaves](#how-the-site-behaves)
  - [Web settings](#web-settings)
  - [Tenant store](#tenant-store)
  - [Tenant jobs](#tenant-jobs)
- [Docker](#docker)
- [Azure hosting](#azure-hosting)
- [Development](#development)
- [Architecture](#architecture)
- [Roadmap](#roadmap)
- [Security and compliance](#security-and-compliance)
- [Documentation](#documentation)

<!-- /toc -->

## Status

> **Prod is live** (`dryRun=false`) on the multi-user tenant path at the
> latest infra tag `infra/v3.25.0` (2026-11-27; the site is https://spicyteetimebooker.com; the tenant path since MU-18 stage B, `infra/v3.0.0`): tenant booker and watcher over Cosmos, the invite-only
> web app, and ACS email. Release history: [docs/RELEASES.md](./docs/RELEASES.md).

| Environment | What runs |
|---|---|
| **Prod** | Booking jobs at 05:50 ET daily, the watcher every 10 minutes, the web app on one warm replica. Real bookings |
| **Dev** | The same tenant path in dry-run (since MU-17), auto-deployed from `main`, watcher hourly. It sends no email unless its booker fails (invitations excepted) |
| **Local** | The single-user TOML path (`teetime run` / `watch`), kept for course testing only. Since MU-19 (2026-11-14, in prod since `infra/v3.20.0`) no Azure job can run it, and a rollback is a redeploy of the previous tag |

- **Adapters.** ForeUP: live bookings at Mangrove Bay since M6. TeeItUp: live booking and cancel
  confirmed against Sydney Marovitz (2026-05-29).
- **Live in prod.** Per-person dates and weekly bookings with ranked (course, time window)
  options, one reservation per day, a booking cutoff each person can set (default 16:00 the day
  before), skips per person on the site, the cancellation watcher with auto-upgrade, and the 06:00
  race path (login pre-warm, pre-solved CAPTCHAs, a staggered blind-POST burst).
- **Cut on purpose.** M2.T3 in-run reconciliation (the watcher reconciles an uncertain booking on
  its next poll), and M3 SQLite and M4 email for the single-user path (the live
  `list_reservations()` check is the double-booking guard; the course emails confirmations).

## How it works

**The 06:00 booking job** fires every morning at 05:50 ET (two Azure Container Apps Jobs, one per
DST half; the wrong-season one exits at the DST gate).

```mermaid
flowchart LR
    A["05:50 ET<br/>job starts"] --> B["Log in,<br/>pre-solve CAPTCHAs"]
    B --> C["Busy-wait<br/>to 06:00:00"]
    C --> D{"Blind POSTs<br/>across T0"}
    D -- "one or more booked" --> E["Keep the best,<br/>cancel any extra"]
    D -- "none booked" --> F["Re-check reservations,<br/>one fresh search"]
    F --> G["Book the slot nearest<br/>the window midpoint"]
```

1. The run picks up the dates that open that morning (7 days ahead at Mangrove Bay) and does
   nothing for anyone who asked for none. A date past its booking cutoff or skipped is left alone.
2. During the wait the bot logs in and pre-solves CAPTCHAs, then busy-waits to T0.
3. At T0 Mangrove Bay **blind-POSTs** the top slots nearest the window midpoint without waiting
   for a search: up to `scheduler.blind_post_max_count` (default 2) POSTs, staggered
   `-369 / 0` ms across the open (one early, one at T0). It keeps the best booking and cancels
   any extra. ForeUP's one-reservation-per-day rule rejects the surplus POST once one lands; that
   is the accepted cost of the hedge.
4. Only if no blind POST books does it re-check for an existing booking and run one fresh search,
   picking the slot **closest to the window midpoint** (a 4xx moves to the next-ranked slot).
5. A live `list_reservations()` check before booking guards against double-booking. The booking
   POST itself is never retried.

**The cancellation watch job** runs every 10 minutes in prod, year-round:

1. It polls on every run (no time-of-day gate), so it sees the 06:00 drop and early cancellations.
2. Each run checks every wanted date still inside its cutoff, one reservation per day. The search
   is scoped per date, so Saturday and Sunday can have different windows.
3. It books an open slot in the preferred window at once (including an early-morning recovery if
   the 06:00 race missed), and upgrades a held booking to a closer-to-midpoint slot.

## Quick start

Prerequisites: Python 3.15+ and [`uv`](https://docs.astral.sh/uv/) (`brew install uv`). The demo
below uses a fake in-process adapter, so no course account is needed.

```bash
git clone https://github.com/wardcrazy01894/TeeTimeBooker.git
cd TeeTimeBooker
uv sync
cp config/example.toml config/local.toml
cp .env.example .env && $EDITOR .env        # placeholder values are fine for the demo
set -a && source .env && set +a
uv run teetime run --config config/example.toml --dry-run true --use-fake-adapter
```

To try the website locally (in-memory store, no Azure): set the [web settings](#web-settings),
then `uv run teetime web --port 8000`.

## Configuration

This section is the single-user TOML path; the hosted site keeps each person's choices in its own
store. Secrets never live in TOML: the config names env vars and the loader resolves them at
runtime. Variable names are listed in `.env.example` and match the `*_env` defaults in
`config/example.toml`. Wrap values containing `&`, `!` or `$` in **single quotes**
(`MB_PASSWORD='yourpass&word'`).

| Setting | What it does |
|---------|--------------|
| `[[request.time_windows]]` | Each window carries a `weekday`; wanted days are derived from them. Several windows may share a day (list order is preference, one booking per day) |
| `request.booking_cutoff` | Default `{ days_before = 1, time_of_day = 16:00:00 }`: after 16:00 the day before, no new booking and no upgrade for that date |
| `request.skip_dates_env` | Names an env var (default `TEETIME_SKIP_DATES`) holding ISO dates to skip, e.g. `"2026-06-14, 2026-06-21"`. Unset, empty or malformed means no skips; it never crashes the bot. TOML path only: the hosted site keeps skips per person in its own store (until MU-19 the jobs read this from a Key Vault secret) |
| `scheduler.blind_post_max_count` | Blind-POST burst size at T0, Mangrove Bay only (default `2` since 2026-10-02, was `3`; `0` disables it and uses plain search-then-book). Capped by the pre-solved CAPTCHA pool; primary course, `--wait` path only |
| `scheduler.blind_post_stagger_ms` | Per-POST offsets from T0 (default `[-369, 0]` since 2026-10-04; was `[-400, 0]` until 2026-10-04, `[-400, -250, 0]` since 2026-09-30 and `[-500, -250, 0]` before), paired with the ranked slots. The first equals `-early_arrival_ms`, so the best slot fires at the busy-wait wake |
| `scheduler.blind_post_fallback_token_reserve` | Spare pre-solved CAPTCHA tokens kept for the fallback search (default `2`) |

The tenant booker uses the same `scheduler` defaults.

<details>
<summary><b>Why the burst is staggered</b></summary>

<br>

Every drop in the log window came back 3/3 or 0/3, never mixed, which a real slot race cannot
produce. A POST landing before ForeUP's release flip gets the same `400 "Time not available."` as
a claimed slot. Staggering guarantees one POST after T0 and orders the outcome by offset, so a
pre-open rejection is distinguishable from a lost race.

</details>

## Running

### Local demo (no ForeUP credentials needed)

`--use-fake-adapter` wires an in-process scriptable adapter, so the full orchestrator runs without
touching ForeUP. Placeholder values in `.env` are fine.

```bash
uv run teetime show-config --config config/example.toml                              # secrets masked
uv run teetime run --config config/example.toml --dry-run true --use-fake-adapter    # no POST
uv run teetime run --config config/example.toml --dry-run false --use-fake-adapter   # fake booking
```

### Real bookings

```bash
uv run teetime run --config config/local.toml --dry-run true    # live search, no booking POST
uv run teetime run --config config/local.toml --dry-run false   # live booking
```

### Cancellation watch (one-shot)

One watcher pass over the TOML config; run it by hand to test or to grab a cancellation now.

```bash
uv run teetime watch --config config/local.toml --dry-run true
uv run teetime watch --config config/local.toml --dry-run false
uv run teetime watch --config config/local.toml --dry-run true --date 2026-06-07   # one date
```

The watcher is enabled in the shipped configs (`watcher.enabled = true`); with `--dry-run true` it
looks, ranks and logs but never books. `one_booking_policy` (cancel + rebook to a closer slot) is
enabled per date. When the watcher is disabled the command logs a warning and exits 0.

## Multi-user web app

The invite-only site from [MULTIUSER_PLAN.md](./MULTIUSER_PLAN.md). It is **deployed to prod**
(`teetime-web-prod`, MU-18) and to dev (`teetime-web-dev`, dry-run, MU-17). Users bring their own
ForeUP login (stored AES-GCM-encrypted), pick ranked (course, time window) options, and the tenant
jobs book for every account at the drop.

```bash
uv run teetime web --host 127.0.0.1 --port 8000
```

### Pages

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

<details>
<summary><b>Page-by-page details</b></summary>

<br>

**`/` Dashboard.** A "Connect a course" call to action until the first course is connected; then
your dates for the next 21 days with their status and booked tee time. A booked tee time has a
**Cancel tee time** button that asks "Yes, cancel this tee time" first (same rules as on `/dates`).

**`/dates`.**

- "Book a date": the [ranked form](#the-ranked-form), with its own "Stop looking" cutoff or your
  account's.
- Each date's **Until** column is the moment the bot stops looking for it, on the course's clock.
- Skip or unskip a rule date, withdraw a one-off, re-request after a cancel (a one-off that keeps
  the cancelled booking's own cutoff, if it had one).
- **Cancel a booked tee time**: a 60 s lease, one login, and it needs a trustworthy reservation
  list. A booking the bot did not make needs an extra confirm, a tee time that has already
  started is refused (2026-11-27), and a dry-run site never cancels.

**`/rules`.** "New weekly booking" (with its own "Stop looking" cutoff or your account's; a rule
with its own says "stops looking …" in its listing) and the list of standing rules. A
single-window rule edits in place (from the next drop; its cutoff too, which moves the rule's
pending AND booked dates at once); a ranked one is replaced by deactivating it and saving a new
one. Deactivated rules fold into a closed "Inactive weekly bookings" disclosure (2026-10-08), out
of the way but still there to reactivate.

**`/history`** (2026-11-16). Your past dates from the last 365 days, newest first, with what you
asked for and what became of each:

- booked (with the tee time and which ranked option it was), cancelled by you or at the course
  (the tee time it had is kept), lost (never booked before the cutoff) or skipped;
- a **How** column for a date that held a tee time: when tee times opened, found later, upgraded
  to a better time, confirmed later, adopted, or not booked by the bot;
- a count per outcome.

Read-only, from the site's records; never a course login. Today and later stay on the dashboard.

**`/accounts` Connected Courses** (called "Accounts" until 2026-09-29; the URL is unchanged).

- Connect a course login: checked with ONE live login, never retried. At most 5 attempts per user
  and 3 per login per hour, 30 site-wide, and a 15-minute pause after 2 attempts on one login.
- Set the default max price per player, re-verify a rejected login, and **Refresh from course**
  (cached 2 minutes, at most 6 per account per hour).
- The Connect form says it uses the login you ALREADY have at the course (it creates no account)
  and links the course's own booking site to create one (2026-10-01). A course already connected
  leaves the dropdown; with every course connected the form is replaced by a pointer to Re-verify.
- Every course states its **release cycle** (Mangrove Bay: tee times open 7 days ahead at 6:00 AM
  Eastern, so book a date 7+ days out for first pick), on its card here and next to both booking
  forms.
- The operator also gets **Adopt existing bookings**, used once at the prod cutover to record the
  old bot's live reservations as the bot's own (MU-16b).

**`/me` Your account** (click your name next to Sign out).

- Who you are signed in as, and a **Your name** box: the name the invite or your sign-in gave us
  is only the default; what you save is how the emails greet you and how the operator sees you.
- Your own **Booking cutoff** (2026-10-08): an hour and a day count, e.g. noon the day before or
  4 PM two days before; the site default is 4 PM the day before. Until that moment the bot keeps
  booking the date and upgrading to a better tee time; after it what you hold is final. Saving
  moves your pending and booked dates onto it, and every page and email words the cutoff as yours.
- A weekly or one-off booking can carry its **own** cutoff instead (the "Stop looking" pickers on
  its form): "Friday noon for Saturday, Friday 4 PM for Sunday". Such a booking keeps it when you
  change your account's.

**`/feedback`.** **Report a bug** (a button in the top bar of every signed-in page, next to Sign
out) and **Request a course** (on Connected Courses and the dashboard's Start-here card): one
short form that emails the operator with your name, email and the page you came from. A bug report
also carries diagnostics (build, browser, your courses, next 21 days' dates, last 10 actions). In
prod each report is also filed as an anonymized issue in this public repo: the message (in a code
block), the page, an anonymous reporter tag and anonymized diagnostics; never a name, email or id.
The page thanks you at once: the issue and the email are sent in the background after the
response.

**`/admin/users`** (operator only).

- Invite users: Invite emails an invitation to sign in with Google. A still-invited person gets
  Resend invite and Uninvite (asks first); a signed-in person is Disabled instead. The invite is
  created at once and the email goes out in the background after the response, so the page never
  waits on it; the audit log records whether it was sent.
- A list of everyone (invited and not yet signed in, active, disabled) with their sign-in
  provider, connected courses, weekly bookings and next-21-day dates, plus a Disable/Enable button
  per signed-in user.
- Each signed-in person links to **their own page** (`/admin/users/{id}`): sign-in, connected
  courses with status, login and snapshot age, weekly bookings, the next 21 days' dates with what
  they asked for, status and booked tee time, and their past dates as their own `/history` lists
  them. The same read-only view as their own pages, never a course login.
- Who tried to sign in without an invite (verified emails, attempts, first/last try, kept 90 days
  after the last try), with an Invite button per email.

**`/admin/upcoming`** (operator only, 2026-11-26; linked from Users as **Upcoming tee times**).
One page of every person's dates from today through the next 21 days. **Booked** lists each tee
time soonest first (date, tee time, person, course, players, what was asked for, and until when
the bot still upgrades it); **Still looking** lists the dates with no tee time yet. Skipped and
cancelled dates are left out. The same records each person's own dashboard shows; read-only,
never a course login.

**`/admin/bookings`** (operator only, 2026-11-16; linked from Users as **Tee times used**). One
page of what every person booked and used, to charge by.

- Pick a window: last 30 / 90 / 365 days, this month, last month. Day windows and this month end
  today; months are Eastern calendar months.
- A tee time is *used* from its tee time on, the same day, if the course still listed it an hour
  before its tee time. The course drops a reservation from its upcoming list at check-in, so one
  that disappears around its tee time is used; one that disappears earlier is cancelled.
- **By person** counts used tee times and their players, plus cancelled ones and ones the bot did
  not book. **Tee times** lists each with date, person, course, tee time, players and how it was
  booked.
- Booked-then-cancelled dates are hidden until **Show cancelled**, and are never counted as used.
  A reservation the bot did not make is listed in grey and not counted, and one ranked request is
  charged once (a second tee time still held for it shows as an extra booking).
- Read-only links, never a course login.

</details>

### The ranked form

The booking form on `/dates` and `/rules` (MU-R3):

- **The date**: a month calendar paged left/right (the browser's date box without script).
- **Players**: a 1 / 2 / 3 / 4 button row.
- **Up to 6 (course, window) options**, each with a rank. Courses may repeat and interleave;
  ranks are renumbered 1..N.
- **A max price per player per course**: blank means that course's default, $100 unless changed
  on `/accounts`.

It saves one row or rule per course sharing a group. The bot books the best-ranked option
available, holds one tee time per day, and moves to a better-ranked option if one opens. If one
course cannot be saved the others still are, and the page says which. Skip, withdraw and
deactivate act on the whole group.

Under "Time slots, best first" a **"How the bot picks your tee time"** panel (closed by default)
explains the rule with a worked example: an SVG timeline of 8:00-10:00 AM at Mangrove Bay and the
times in the order the bot tries them (9:00, then 9:07 "7 min after", then 8:52 "8 min before",
...), computed from the real tee grid by `web/ranking_explainer.py` and pinned to the engine's
order.

### How the site behaves

- **Works without JavaScript.** Plain HTML forms; the one script (`/static/app.js`, same-origin)
  only adds conveniences such as "Add another time slot".
- **Course names, never ids.** Courses are shown by name ("Mangrove Bay", from
  `courses/names.py`).
- **One stylesheet** with light and dark themes. Every page ends with a one-line footer credit,
  "A Spicy Al Software Solution", linking to spicyals.com (the shared layout).
- **Time pickers follow the tee sheet.** Every From/To time is a list of quarter hours bounded by
  the course's tee-sheet hours (one line per course in `courses/names.py`, Mangrove Bay 6:30
  AM-7:00 PM), never a free time box offering 4 AM. With script each option row's lists follow the
  course chosen on that row; without it the lists span all your courses and the server refuses a
  window outside the chosen course's hours, naming the course and its hours (2026-10-02).
- **Sign-in is Google OAuth** in every deployed env, and only an email the operator invited can
  sign in. A person on a non-Gmail address (comcast.net, say) creates a Google account on that
  address first; the sign-in page says how. GitHub sign-in is supported in code but unwired in
  infra.
- Without `TENANT_CREDS_KEYRING`, connect/refresh/cancel answer "not available".

### Web settings

The site fails closed if a required setting is missing.

| Env var | Purpose |
|---------|---------|
| `TEETIME_PUBLIC_BASE_URL` | Public origin used for the OAuth callback URL |
| `WEB_SESSION_SECRET` | Signs the session cookie |
| `OAUTH_GOOGLE_CLIENT_ID` / `OAUTH_GOOGLE_CLIENT_SECRET` | Google sign-in (at least one provider is required; deployed as Key Vault secrets) |
| `OAUTH_GITHUB_CLIENT_ID` / `OAUTH_GITHUB_CLIENT_SECRET` | GitHub sign-in (optional; unset in every deployed env) |
| `TEETIME_OPERATOR_EMAIL` | Bootstraps the first operator (no invite needed); operators, including anyone invited with the Operator role, can use `/admin/users` (deployed: from the `OPERATOR-NOTIFY-EMAIL` Key Vault secret) |
| `TEETIME_WEB_DRY_RUN` | `true` (default) or `false`; a dry-run site never cancels a real reservation |
| `TEETIME_CANONICAL_HOST_REDIRECT` | `false` (default) or `true`; redirect any other host (`www.`, the old `*.azurecontainerapps.io` name) to `TEETIME_PUBLIC_BASE_URL`. Set by Bicep iff a custom domain is configured (prod: `https://spicyteetimebooker.com`) |
| `TEETIME_ENV` / `TEETIME_BUILD` | Optional; the environment name and the image tag (git sha), set by Bicep. Shown in bug-report diagnostics |
| `GITHUB_ISSUES_REPO` / `GITHUB_ISSUES_TOKEN` | Optional pair: file site reports as anonymized issues in that repo (prod: this public repo; token from the `GITHUB-ISSUES-TOKEN` Key Vault secret, Issues read+write only). Unset, or only one set = off |
| `WEB_FORWARDED_ALLOW_IPS` | Proxy IPs uvicorn trusts for forwarded headers (default `127.0.0.1`, ACA's ingress sidecar) |

### Tenant store

Every tenant command (`tenant-run`, `tenant-plan`, `tenant-watch`, `tenant-migrate`, `web`) opens
the store the same way:

- with `TENANT_COSMOS_ENDPOINT` set, **Cosmos** (Entra auth only: the managed identity in Azure,
  your `az login` locally);
- with nothing set, an empty **in-memory** store and a loud WARNING;
- anything half-configured refuses to start.

| Env var | Purpose |
|---------|---------|
| `TENANT_COSMOS_ENDPOINT` | Cosmos endpoint (`https://<account>.documents.azure.com:443/`); unset = in memory |
| `TENANT_COSMOS_DATABASE` | `dev` or `prod`; REQUIRED with the endpoint, never defaulted |
| `AZURE_CLIENT_ID` | The user-assigned managed identity's client id (set by Bicep on every job and the web app) |
| `TENANT_COSMOS_CONTAINER_SUFFIX` | `-ci` selects the integration suite's CI containers (dev only); never set by a job |

### Tenant jobs

| Command | What it does |
|---------|--------------|
| `teetime tenant-run --event mb0600et [--dry-run true\|false] [--wait/--no-wait]` | One multi-user booking run for a release event. `--wait` is the cron path: NTP offset, DST gate, then the unchanged per-account race |
| `teetime tenant-plan --event mb0600et` | Prints the event's pending rows and blind-slot allocation; no ForeUP call |
| `teetime tenant-watch --dry-run true` | One tenant-watcher pass: shared searches, logins only on an opportunity, snapshot trust, vanish and adoption handling, ownership-gated upgrades |
| `teetime tenant-migrate` | Runs the ordered data migrations (v1 ships none). Requires Cosmos; it is what the Manual `teetime-migrate-<env>` job runs, and CI starts it after deploy pass 2 on every deploy |

`tenant-run` exits non-zero only for systemic causes (store, keyring, a decrypt failure,
CAPTCHA/OTP, an uncertain booking, the self-deadline, a failed outcome write, or an operator
summary that could not be sent); one user's miss or bad password exits 0 and is reported by email.

| Env var | Read by | Purpose |
|---------|---------|---------|
| `TENANT_CREDS_KEYRING` | `tenant-run`, `tenant-watch`, `web` | Credential keyring (required by the jobs; optional for `web`) |
| `TWOCAPTCHA_API_KEY` | `tenant-run`, `tenant-watch` | 2captcha key for the shared per-course CAPTCHA pool (not needed with `--dry-run true`) |
| `OPERATOR_NOTIFY_EMAIL` | `tenant-run`, `tenant-watch` | Operator-summary recipient for `tenant-run` (unset means every summary send fails and a run with anything to report exits non-zero). For `tenant-watch` it adds one short operator email per booking or upgrade made between release runs, so the operator hears about every tee time (2026-10-01), with the tee time and ranked choice, the windows, party and price cap asked for, the reservation id and the cutoff (2026-10-06); unset = the user is mailed alone. (The web shares the notifier wiring but never books; its operator address is `TEETIME_OPERATOR_EMAIL`) |
| `ACS_EMAIL_CONNECTION` | all three | ACS connection string (a Key Vault secret; the access key is masked in logs) |
| `ACS_EMAIL_SENDER` | all three | Sender on the Azure-managed domain, e.g. `DoNotReply@<guid>.azurecomm.net` |

Notifications go out through Azure Communication Services over REST (no SDK). Every email is
written as plain text and sent with an HTML part derived from it (`tenant/email_html.py`): the
cards become tables so their values line up in a proportional font too (Gmail showed "Date:"
two spaces left of "Course:" before 2026-10-23); the words are identical in both parts.

## Docker

```bash
docker build -t teetime:dev .
set -a && source .env && set +a
docker run --rm \
  -e MB_USERNAME -e MB_PASSWORD \
  -e PLAYER1_EMAIL -e PLAYER1_PHONE -e PLAYER1_MB_MEMBER \
  -e TWOCAPTCHA_API_KEY \
  teetime:dev \
  uv run teetime run --config /app/config/container.toml --dry-run true
```

The image bakes in `config/container.toml`, the single-user TOML config, and that path reads its
secrets from the env vars above. It always books a foursome, but only **Player 1** (the account
holder) needs contact details: ForeUP transmits only the player count, so guests 2–4 are name-only.
No Azure job runs this config since MU-19 (the jobs run `tenant-run` / `tenant-watch` and no longer
inject these env vars); `tests/test_container_config_parity.py` fails the build if `compute.bicep`
wires one of them again. The TOML path is stateless between runs and logs to stdout.

## Azure hosting

The booking and watch schedules run as **Azure Container Apps Jobs** on UTC crons, secrets live in
**Azure Key Vault**, and the multi-user site is a **Container App** (prod keeps one replica warm,
dev scales to zero). The jobs run only the tenant path (MU-19), which reads Cosmos with its
managed identity.

**Cost: about $12 a month** for both environments. Billed in October 2026, the last full month:

| Service | October 2026 | What it is |
|---|---|---|
| Azure Container Apps | $6.81 | Prod's always-warm web replica; the jobs sit inside the monthly free grant |
| Container Registry | $5.16 | One shared Basic registry |
| Key Vault | $0.36 | Secret reads by the jobs and the web app |
| ACS Email | $0.01 | Per message sent |
| Cosmos DB, Log Analytics | $0.00 | Free tier |
| **Total** | **$12.34** | November 2026 is tracking the same ($11.12 through the 29th) |

| | Dev | Prod |
|---|---|---|
| Deploy | Auto on merge to `main` | Manual approval, tagged `infra/vX.Y.Z` |
| Mode | `dryRun = true` | `dryRun = false` |
| Booking/watch | Tenant path (`tenant-run` / `tenant-watch`), watcher hourly | Tenant path since MU-18 stage B (`infra/v3.0.0`; was TOML `run` / `watch`), watcher every 10 min |
| TOML job wiring | Removed at MU-19 (2026-11-14) | Removed in prod since `infra/v3.20.0` (2026-11-15) |
| Web app, ACS email, Cosmos | Deployed (`deployWebApp`/`deployAcsEmail = true`) | Deployed since MU-18 stage A (`infra/v2.17.0`) |

- **IaC:** Bicep modules `identity`, `registry` (one shared ACR in `rg-teetime-shared`) with
  `acr-pull-cross-rg` for each env's pull grant, `keyvault`, `logs`, `compute`, `budget`,
  `killswitch` + `killswitch-rbac-prod`, `webapp`, `email`, and the standalone `cosmos` account.
  Booking jobs are derived from `infra/bicep/release_events.json`.
  `.github/workflows/azure-iac.yml` runs `bicep build` on PRs and deploys.
- **Cost killswitch:** a $50 actual-spend budget fires a Logic App that disables and stops every
  ACA Job and stops the web apps; a $20 email-only budget is the early warning.
- **CI auth:** OIDC federated credentials, no client secret. GitHub secrets (AZURE_PLAN §8.2):

```
AZURE_CLIENT_ID       # 7a9c17a4-b65b-4028-99db-6a099d2b9524
AZURE_TENANT_ID       # 5151757e-ef5b-42a5-a09b-6410b40b2186
AZURE_SUBSCRIPTION_ID # 3f82c7e1-4b1b-4a55-b905-d79f65c6887d
```

See [infra/AZURE_PLAN.md](./infra/AZURE_PLAN.md) for the architecture, cost breakdown, security
checklist and deploy runbooks.

## Development

```bash
uv run pytest                        # tests
uv run pytest -m "not integration"   # skip live-network tests (CI default)
uv run mypy                          # strict type-check (must pass to merge)
uv run ruff check . && uv run ruff format .
git config core.hooksPath .githooks  # once per clone: pre-push runs CI's checks
```

Work is strict red-green TDD; see [CLAUDE.md](./CLAUDE.md). CI gates every merge on five checks:
`test / lint / typecheck`, `docker build`, `docker smoke`, `bicep lint` and `secret scan`.

<details>
<summary><b>Live ForeUP drift canary</b> (manual, before a weekend)</summary>

<br>

`tests/test_foreup_canary.py` is the only guard that catches ForeUP changing its login,
reservation or slot shape (or `BLIND_POST_TEMPLATE` drift) before a 06:00 drop; respx tests only
check what the bot sends. It is `integration`-marked, skips without credentials, and does NOT
book. Also in AZURE_PLAN §10.4.

```bash
MB_USERNAME=… MB_PASSWORD=… uv run pytest -m integration tests/test_foreup_canary.py -v
```

</details>

<details>
<summary><b>Cosmos tenant-store conformance</b> (manual)</summary>

<br>

CI runs the full `TenantStoreConformance` suite over an in-process fake of the Cosmos container
API. The same suite runs against the real free-tier `dev` database, `integration`-marked and
skipped unless the variables below are set. It uses only the `tenant-ci` / `global-ci` containers
(the `-ci` suffix is required), authenticates with your `az login` (key auth is disabled), and
needs your principal to hold Data Contributor on those containers (MULTIUSER_PLAN §10.5). Every
test EMPTIES both CI containers, so run it from one machine at a time.

```bash
az login
TENANT_COSMOS_ENDPOINT=https://cosmos-teetime-shared.documents.azure.com:443/ \
TENANT_COSMOS_CONTAINER_SUFFIX=-ci TENANT_COSMOS_DATABASE=dev \
  uv run pytest -m integration tests/tenant/cosmos/test_cosmos_store.py -v
```

</details>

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

The single-user TOML path wires the same engine with throwaway parts:

```
CLI (TOML path) → Orchestrator / WatchOrchestrator → CourseAdapter (ForeUP / TeeItUp)
                                                   → BookingStore  (InMemoryStore, per run)
                                                   → Notifier      (ConsoleNotifier, stdout)
```

Every subsystem is `Protocol`-typed; the orchestrators wire them together and nothing else crosses
subsystem boundaries. Orchestrators are single-invocation: one check per job execution, with the
cron loop outside. See [PLAN.md](./PLAN.md) and [MULTIUSER_PLAN.md](./MULTIUSER_PLAN.md).

## Roadmap

| Milestone | Scope | Status |
|---|---|---|
| M0–M2 | Skeleton, foundations (`Clock`, config, CLI), orchestrator + state machine + idempotency | ✅ Done (M2.T3 cut: the watcher reconciles asynchronously, PLAN §9.1) |
| M3 / M4 | SQLite persistence / email notifications (single-user) | ✂️ Dropped: the live `list_reservations()` check is the guard; the course sends confirmations |
| M5 | ForeUP adapter | ✅ Done |
| Spike S3 | TeeItUp adapter (Sydney Marovitz, live booking + cancel) | ✅ Done |
| M6 | End to end + prod cutover | ✅ Done; a real race on 2026-06-07 lost on CAPTCHA latency and led to #67/#68; superseded by the multi-day re-architecture, live since `infra/v2.1.0` |
| M-feature-1/2/3 | Cancellation watcher, auto-upgrade, midpoint-distance ranking | ✅ Done |
| Blind-POST | Concurrent T0 book POSTs for the MB morning grid + watcher crash-net, later staggered | ✅ Done, live since `infra/v2.5.0` |
| M-azure | Bicep IaC, container runtime | ✅ Done |
| Multi-user site | MULTIUSER_PLAN MU-1 … MU-19, MU-R1 … MU-R3 | ✅ Done; live in prod since MU-18 (`infra/v3.0.0`); MU-19 retired the TOML job wiring (2026-11-14) |
| MU-20 | Remove the TOML CLI | ✂️ Dropped: the operator keeps it for local course testing |

Engine milestones in detail: [PLAN.md §16](./PLAN.md) and §20. Multi-user milestones:
[MULTIUSER_PLAN.md §12](./MULTIUSER_PLAN.md). Future wants: [BACKLOG.md](./BACKLOG.md).

## Security and compliance

- **Secrets** come from env vars (Key Vault in Azure), never TOML; log handlers redact secrets,
  including exact registered literals such as decrypted passwords.
- **Player PII** is SHA-256-prefixed before any attempt-log write.
- **Card data.** ForeUP: none handled (card on file at ForeUP). TeeItUp: card details go directly
  to `tr.gnsvc.com` (GolfNow payments), stored only in `.env` (gitignored), never in config or
  logs.
- **Multi-user.** ForeUP passwords are AES-GCM-encrypted with an account-bound AAD; sign-in is
  invite-only.
- **Anti-bot etiquette.** Honest User-Agent, ≥250 ms between requests, automatic 429 backoff. The
  one exception is the Mangrove Bay T0 blind-POST burst: a handful of book POSTs staggered across
  a ~369 ms window, no slot POSTed twice, all but the best cancelled at once, still one booking
  per request. See [PLAN.md §12](./PLAN.md).

## Documentation

| Doc | Read it for |
|-----|-------------|
| [PLAN.md](./PLAN.md) | Engine design: state machine, DST math, etiquette, milestones |
| [MULTIUSER_PLAN.md](./MULTIUSER_PLAN.md) | The multi-user website design and its milestones |
| [infra/AZURE_PLAN.md](./infra/AZURE_PLAN.md) | Azure hosting: Container Apps Jobs, Bicep, OIDC CI, runbooks |
| [CLAUDE.md](./CLAUDE.md) | Contributor and agent notes: current status, invariants, TDD, docs rules |
| [docs/RELEASES.md](./docs/RELEASES.md) | Every prod infra tag |
| [docs/MULTIUSER_AS_BUILT.md](./docs/MULTIUSER_AS_BUILT.md) | How each multi-user milestone was built |
| [docs/plans/](./docs/plans/) | Shipped design plans (historical) |
| [BACKLOG.md](./BACKLOG.md) | Future wants (courses to add, deferred items) |
| `config/example.toml` | Copy to `config/local.toml` and edit before running |

---

<p align="center"><sub>A Spicy Al Software Solution</sub></p>
