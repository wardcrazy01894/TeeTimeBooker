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
