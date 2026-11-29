# Running the bot

Back to the [README](../README.md). Settings and env vars: [CONFIGURATION.md](./CONFIGURATION.md).

<!-- toc -->
## Contents

- [Local demo (no ForeUP credentials needed)](#local-demo-no-foreup-credentials-needed)
- [Real bookings](#real-bookings)
- [Cancellation watch (one-shot)](#cancellation-watch-one-shot)
- [The web app](#the-web-app)
- [Tenant jobs](#tenant-jobs)
- [Docker](#docker)
- [How a run works, in detail](#how-a-run-works-in-detail)

<!-- /toc -->

## Local demo (no ForeUP credentials needed)

`--use-fake-adapter` wires an in-process scriptable adapter, so the full orchestrator runs without
touching ForeUP. Placeholder values in `.env` are fine.

```bash
uv run teetime show-config --config config/example.toml                              # secrets masked
uv run teetime run --config config/example.toml --dry-run true --use-fake-adapter    # no POST
uv run teetime run --config config/example.toml --dry-run false --use-fake-adapter   # fake booking
```

## Real bookings

```bash
uv run teetime run --config config/local.toml --dry-run true    # live search, no booking POST
uv run teetime run --config config/local.toml --dry-run false   # live booking
```

## Cancellation watch (one-shot)

One watcher pass over the TOML config; run it by hand to test or to grab a cancellation now.

```bash
uv run teetime watch --config config/local.toml --dry-run true
uv run teetime watch --config config/local.toml --dry-run false
uv run teetime watch --config config/local.toml --dry-run true --date 2026-06-07   # one date
```

The watcher is enabled in the shipped configs (`watcher.enabled = true`); with `--dry-run true` it
looks, ranks and logs but never books. `one_booking_policy` (cancel + rebook to a closer slot) is
enabled per date. When the watcher is disabled the command logs a warning and exits 0.

## The web app

```bash
uv run teetime web --host 127.0.0.1 --port 8000
```

With no Cosmos endpoint set it runs on an empty in-memory store. Required settings:
[CONFIGURATION.md](./CONFIGURATION.md#web-settings). What the pages do: [WEB_APP.md](./WEB_APP.md).

## Tenant jobs

| Command | What it does |
|---------|--------------|
| `teetime tenant-run --event mb0600et [--dry-run true\|false] [--wait/--no-wait]` | One multi-user booking run for a release event. `--wait` is the cron path: NTP offset, DST gate, then the unchanged per-account race |
| `teetime tenant-plan --event mb0600et` | Prints the event's pending rows and blind-slot allocation; no ForeUP call |
| `teetime tenant-watch --dry-run true` | One tenant-watcher pass: shared searches, logins only on an opportunity, snapshot trust, vanish and adoption handling, ownership-gated upgrades |
| `teetime tenant-migrate` | Runs the ordered data migrations (v1 ships none). Requires Cosmos; it is what the Manual `teetime-migrate-<env>` job runs, and CI starts it after deploy pass 2 on every deploy |

`tenant-run` exits non-zero only for systemic causes (store, keyring, a decrypt failure,
CAPTCHA/OTP, an uncertain booking, the self-deadline, a failed outcome write, or an operator
summary that could not be sent); one user's miss or bad password exits 0 and is reported by email.

Env vars: [CONFIGURATION.md](./CONFIGURATION.md#tenant-jobs-and-email).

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

## How a run works, in detail

### The 06:00 booking job

It fires every morning at 05:50 ET: two Azure Container Apps Jobs, one per DST half; the
wrong-season one exits at the DST gate.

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

### The cancellation watch job

It runs every 10 minutes in prod, year-round:

1. It polls on every run (no time-of-day gate), so it sees the 06:00 drop and early cancellations.
2. Each run checks every wanted date still inside its cutoff, one reservation per day. The search
   is scoped per date, so Saturday and Sunday can have different windows.
3. It books an open slot in the preferred window at once (including an early-morning recovery if
   the 06:00 race missed), and upgrades a held booking to a closer-to-midpoint slot.

### Environments

| Environment | What runs |
|---|---|
| **Prod** | Booking jobs at 05:50 ET daily, the watcher every 10 minutes, the web app on one warm replica. Real bookings |
| **Dev** | The same tenant path in dry-run (since MU-17), auto-deployed from `main`, watcher hourly. It sends no email unless its booker fails (invitations excepted) |
| **Local** | The single-user TOML path (`teetime run` / `watch`), kept for course testing only. Since MU-19 (2026-11-14, in prod since `infra/v3.20.0`) no Azure job can run it, and a rollback is a redeploy of the previous tag |

| | Dev | Prod |
|---|---|---|
| Deploy | Auto on merge to `main` | Manual approval, tagged `infra/vX.Y.Z` |
| Mode | `dryRun = true` | `dryRun = false` |
| Booking/watch | Tenant path (`tenant-run` / `tenant-watch`), watcher hourly | Tenant path since MU-18 stage B (`infra/v3.0.0`; was TOML `run` / `watch`), watcher every 10 min |
| TOML job wiring | Removed at MU-19 (2026-11-14) | Removed in prod since `infra/v3.20.0` (2026-11-15) |
| Web app, ACS email, Cosmos | Deployed (`deployWebApp`/`deployAcsEmail = true`) | Deployed since MU-18 stage A (`infra/v2.17.0`) |

Prod keeps one web replica warm; dev scales to zero. `.github/workflows/azure-iac.yml` runs
`bicep build` on PRs and deploys.

### The single-user TOML path

The single-user TOML path wires the same engine with throwaway parts:

```
CLI (TOML path) → Orchestrator / WatchOrchestrator → CourseAdapter (ForeUP / TeeItUp)
                                                   → BookingStore  (InMemoryStore, per run)
                                                   → Notifier      (ConsoleNotifier, stdout)
```
