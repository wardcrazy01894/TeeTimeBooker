# Configuration

Back to the [README](../README.md). Commands: [RUNNING.md](./RUNNING.md).

<!-- toc -->
## Contents

- [TOML settings (single-user path)](#toml-settings-single-user-path)
- [Web settings](#web-settings)
- [Tenant store](#tenant-store)
- [Tenant jobs and email](#tenant-jobs-and-email)

<!-- /toc -->

## TOML settings (single-user path)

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

## Web settings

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

## Tenant store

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

## Tenant jobs and email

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
