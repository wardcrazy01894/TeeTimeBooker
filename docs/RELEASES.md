# Release history

> **Status:** living log of every prod infra tag, newest first. The CURRENT prod tag is stated in
> README.md, CLAUDE.md and PLAN.md (CI checks they agree: `tests/test_docs_consistency.py`); add a
> section here on every prod deploy.

Moved out of the root CLAUDE.md Status section on 2026-09-26, where each release was repeated two
or three times. Facts are unchanged; only the repetition is gone. Dev auto-deploys from `main` on
every merge and is not tagged.

<!-- toc -->
## Contents

- [Summary](#summary)
- [infra/v3.26.0: 2026-12-26 (`main`@`562af5c`)](#infrav3260-2026-12-26-main562af5c)
- [infra/v3.25.0: 2026-11-27 (`main`@`38b3186`)](#infrav3250-2026-11-27-main38b3186)
- [infra/v3.24.0: 2026-11-27 (`main`@`58f7753`)](#infrav3240-2026-11-27-main58f7753)
- [infra/v3.23.0: 2026-11-26 (`main`@`16e5c5b`)](#infrav3230-2026-11-26-main16e5c5b)
- [infra/v3.22.0: 2026-11-16 (`main`@`ed1f4be`)](#infrav3220-2026-11-16-mained1f4be)
- [infra/v3.21.0: 2026-11-16 (`main`@`303ced5`)](#infrav3210-2026-11-16-main303ced5)
- [infra/v3.20.0: 2026-11-15 (`main`@`573613c`)](#infrav3200-2026-11-15-main573613c)
- [infra/v3.19.0: 2026-11-14 (`main`@`64d7b8b`)](#infrav3190-2026-11-14-main64d7b8b)
- [infra/v3.18.0: 2026-11-06 (`main`@`b8b76b9`)](#infrav3180-2026-11-06-mainb8b76b9)
- [infra/v3.17.0: 2026-11-04 (`main`@`1fa6ab5`)](#infrav3170-2026-11-04-main1fa6ab5)
- [infra/v3.16.0: 2026-10-24 (`main`@`441c69e`)](#infrav3160-2026-10-24-main441c69e)
- [infra/v3.15.0: 2026-10-23 (`main`@`b4c6b8f`)](#infrav3150-2026-10-23-mainb4c6b8f)
- [infra/v3.14.0: 2026-10-22 (`main`@`2640b1f`)](#infrav3140-2026-10-22-main2640b1f)
- [infra/v3.13.0: 2026-10-08 (`main`@`69b4a2f`)](#infrav3130-2026-10-08-main69b4a2f)
- [infra/v3.12.0: 2026-10-08 (`main`@`ea796fe`)](#infrav3120-2026-10-08-mainea796fe)
- [infra/v3.11.0: 2026-10-06 (`main`@`ae9345e`)](#infrav3110-2026-10-06-mainae9345e)
- [infra/v3.10.0: 2026-10-04 (`main`@`08c6fe8`)](#infrav3100-2026-10-04-main08c6fe8)
- [infra/v3.9.0: 2026-10-02 (`main`@`68c4b8c`)](#infrav390-2026-10-02-main68c4b8c)
- [infra/v3.8.0: 2026-10-02 (`main`@`f38f481`)](#infrav380-2026-10-02-mainf38f481)
- [infra/v3.7.0: 2026-10-02 (`main`@`b1610f8`)](#infrav370-2026-10-02-mainb1610f8)
- [infra/v3.6.0: 2026-09-30 (`main`@`69abc3a`)](#infrav360-2026-09-30-main69abc3a)
- [infra/v3.5.0: 2026-09-29 (`main`@`8466ad1`)](#infrav350-2026-09-29-main8466ad1)
- [infra/v3.4.0: 2026-09-29 (`main`@`f149142`)](#infrav340-2026-09-29-mainf149142)
- [infra/v3.3.0: 2026-09-29 (`main`@`be66b5a`)](#infrav330-2026-09-29-mainbe66b5a)
- [infra/v3.2.0: 2026-09-29 (`main`@`fbb6b5e`)](#infrav320-2026-09-29-mainfbb6b5e)
- [infra/v3.1.0: 2026-09-28 (`main`@`4421fb0`)](#infrav310-2026-09-28-main4421fb0)
- [infra/v3.0.2: 2026-09-27](#infrav302-2026-09-27)
- [infra/v3.0.1: 2026-09-27](#infrav301-2026-09-27)
- [infra/v3.0.0: 2026-09-27](#infrav300-2026-09-27)
- [infra/v2.17.0: 2026-09-27 (`main`@`6b8122b`)](#infrav2170-2026-09-27-main6b8122b)
- [infra/v2.16.0: 2026-08-24 (`main`@`4462f56`)](#infrav2160-2026-08-24-main4462f56)
- [infra/v2.15.0: 2026-08-16 (`main`@`8342b67`)](#infrav2150-2026-08-16-main8342b67)
- [infra/v2.14.0: 2026-08-15 (`main`@`e6a8abb`)](#infrav2140-2026-08-15-maine6a8abb)
- [infra/v2.13.0: 2026-08-09 (`main`@`de90316`)](#infrav2130-2026-08-09-mainde90316)
- [infra/v2.12.0: 2026-08-02 (`main`@`a7a1a6c`)](#infrav2120-2026-08-02-maina7a1a6c)
- [infra/v2.11.0: 2026-07-18 (`main`@`cdf5618`)](#infrav2110-2026-07-18-maincdf5618)
- [infra/v2.10.0: 2026-07-15 (`main`@`fb2a133`)](#infrav2100-2026-07-15-mainfb2a133)
- [infra/v2.9.0: 2026-07-10](#infrav290-2026-07-10)
- [infra/v2.8.0: 2026-06-29 (`main`@`21b24cf`)](#infrav280-2026-06-29-main21b24cf)
- [infra/v2.7.0: 2026-06-23 (`main`@`b2c0051`)](#infrav270-2026-06-23-mainb2c0051)
- [infra/v2.6.0: 2026-06-23](#infrav260-2026-06-23)
- [infra/v2.5.0: 2026-06-22 (`main`@`ddf0112`)](#infrav250-2026-06-22-mainddf0112)
- [infra/v2.4.0](#infrav240)
- [infra/v2.2.0](#infrav220)
- [infra/v2.1.0: 2026-06-10](#infrav210-2026-06-10)
- [Before v2.1.0](#before-v210)

<!-- /toc -->

## Summary

| Tag | Deployed | `main` | Booking behaviour | Headline |
|-----|----------|--------|-------------------|----------|
| `infra/v3.26.0` | 2026-12-26 | `562af5c` | unchanged (web sign-in page + deps) | The sign-in page carries a link-preview card (title, description, image) for links shared in chats and on social sites; a month of dependency updates: httpx 0.29.0, fastapi 0.168.4, uvicorn 0.58.0, authlib 1.10.0, cryptography 51.0.1, python-multipart 0.0.37, azure-cosmos 4.17.2, azure-identity 1.27.1, a newer `python:3.15-slim` image; ruff 0.17.8, mypy 2.5.0, setup-uv 10.4.2, azure/login 3.1.1 (#386–#391, #393–#400) |
| `infra/v3.25.0` | 2026-11-27 | `38b3186` | unchanged (watcher bookkeeping + web + deps) | The check-in rule turns on the tee time: gone within the hour before it, or later, is played; gone earlier is cancelled. Tee times count as used the same day; the web cancel refuses a started tee time; fastapi 0.165.0, authlib 1.9.10, pydantic 2.14.4, ruff 0.17.6, setup-uv 10.4.0 (#375, #376, #377, #380, #382) |
| `infra/v3.24.0` | 2026-11-27 | `58f7753` | unchanged (watcher bookkeeping + web) | A reservation gone from the course's list on its own day is played, not cancelled: the watcher leaves the row booked and sends no "cancelled at the course" email, and the used-tee-times report counts the five it had written cancelled; footer credit links to spicyals.com (#378, #379) |
| `infra/v3.23.0` | 2026-11-26 | `16e5c5b` | unchanged (web only + web deps) | The operator's upcoming-tee-times page: `/admin/upcoming` lists every person's booked tee times for the next 21 days, soonest first, and the dates still being looked for; fastapi 0.163.1, authlib 1.9.8, python-multipart 0.0.34; pytest-asyncio 1.5.0, ruff 0.17.5 (#371, #372, #373) |
| `infra/v3.22.0` | 2026-11-16 | `ed1f4be` | unchanged (web only) | The operator's tee-times-used report: `/admin/bookings` lists every person's past dates that still held a tee time in a chosen window, counted per person; cancelled ones behind a toggle (#369) |
| `infra/v3.21.0` | 2026-11-16 | `303ced5` | unchanged (web only) | Booking history: `/history` lists a person's past dates with what became of each, the tee time and how it was booked; the operator's page per person shows the same (#367, #368) |
| `infra/v3.20.0` | 2026-11-15 | `573613c` | unchanged (interpreter + job wiring) | Python 3.15 image, CI and tooling floor (pip-api 0.0.35, markupsafe 3.0.4); MU-19: jobs run only the tenant path, six single-user secret refs dropped (#359, #363) |
| `infra/v3.19.0` | 2026-11-14 | `64d7b8b` | unchanged (web footer + patch-level deps) | Footer credit line; pydantic 2.14.3, click 8.5.1, fastapi 0.162.2, opentelemetry-api 1.45.2; ruff 0.17.4 (#358, #360, #361, #362) |
| `infra/v3.18.0` | 2026-11-06 | `b8b76b9` | unchanged (web sign-in dep + CI action) | authlib 1.9.2→1.9.5 for GHSA-gp2m-377p-m4j3, GHSA-9qr6-8289-9j56 (both authorization-server side, not exercised) and GHSA-f7j6-p4qx-gq99 (JOSE HMAC key handling, defence in depth for ID-token verification); setup-uv 10.3.3 (#354, #355, #356) |
| `infra/v3.17.0` | 2026-11-04 | `1fa6ab5` | unchanged (web deps + dev tooling + CI actions) | Dependency sweep: joserfc 1.8.0 (CVE-2026-119284, web sign-in chain) + msgpack 1.2.4 (CVE-2026-114613, dev-only); fastapi 0.162.0, authlib 1.9.2, pydantic 2.14.2, python-multipart 0.0.33, azure-identity 1.27.0; pytest 9.2.0, ruff 0.17.3, mypy 2.4.1; setup-uv 10.3.2, setup-python 7.1.0 (#345, #346, #350, #351, #352) |
| `infra/v3.16.0` | 2026-10-24 | `441c69e` | unchanged (web deps + dev tooling) | Dependency sweep: fastapi 0.151.0 + authlib 1.9.1 (web only); filelock 4.2.4 for three same-day CVEs (dev-only, `pip-audit`'s cache); ruff 0.17.1 (#338, #339, #342) |
| `infra/v3.15.0` | 2026-10-23 | `b4c6b8f` | unchanged (email rendering only) | Every email carries an HTML part beside its plain text, so the cards (Course / Date / Tee time) align in Gmail's proportional font; words identical in both parts (#340) |
| `infra/v3.14.0` | 2026-10-22 | `2640b1f` | unchanged | Dependency + toolchain refresh: certifi 2026.10.19 (PYSEC-2026-4320), pydantic 2.14.1, fastapi 0.143.0, cryptography 50.0.2, azure-identity 1.26.0, aiohttp 3.14.5; ruff 0.17.0, mypy 2.4.0 (#331–#336) |
| `infra/v3.13.0` | 2026-10-08 | `69b4a2f` | unchanged (web; a cutoff a booking sets is honoured) | A booking cutoff per weekly or one-off booking ("Stop looking" pickers), resolved before the person's; Until column on Dates; inactive weekly bookings folded away; the one-date cutoff hint (#327–#329) |
| `infra/v3.12.0` | 2026-10-08 | `ea796fe` | unchanged (email, web; the cutoff a person sets is honoured) | The upgrade email reads as good news and says until when the bot keeps checking; the booking cutoff is per person, set on Your account (#325) |
| `infra/v3.11.0` | 2026-10-06 | `ae9345e` | unchanged (watcher email) | A watcher booking's emails name the tee time (both said only the date); the operator booking notice carries the whole request: tee time + ranked choice, windows, party, price cap, id, cutoff (#323) |
| `infra/v3.10.0` | 2026-10-04 | `08c6fe8` | **changed** (race timing) | Blind-POST first rung `-400` → `-369` ms, per-POST round trip logged, dev sends no email unless its booker fails (#317–#319) |
| `infra/v3.9.0` | 2026-10-02 | `68c4b8c` | unchanged (email, web) | The miss email, Course username hint, operator page per person, Your account (own name), sign-in note for non-Gmail addresses (#307, #309–#314) |
| `infra/v3.8.0` | 2026-10-02 | `f38f481` | **changed** (race timing) | Blind burst 3 → 2, ladder `-400/0`; time pickers bounded to each course's tee-sheet hours (#305, #306) |
| `infra/v3.7.0` | 2026-10-02 | `b1610f8` | unchanged (watcher email, web) | Operator email per watcher booking, cancel email off the request path, Connected Courses UX after the first new user (#301, #302) |
| `infra/v3.6.0` | 2026-09-30 | `69abc3a` | **changed** (race timing) | Blind-POST ladder -400/-250/0 + `too_early` reason, ranking explainer, full-repo-scan fix batch, prod deploys only code on main (#292–#299) |
| `infra/v3.5.0` | 2026-09-29 | `8466ad1` | unchanged (web) | Invite + feedback respond at once, every button shows a click, operator Uninvite (#288, #289) |
| `infra/v3.4.0` | 2026-09-29 | `f149142` | unchanged (web, email, CI) | Mail from hello@spicyteetimebooker.com, Report a bug + Request a course (also filed as anonymized GitHub issues), migrate-start retry (#279–#285) |
| `infra/v3.3.0` | 2026-09-29 | `be66b5a` | unchanged (web, email, infra) | Connect-a-course CTA, "Connected courses", invitation emails + Resend, dashboard Cancel button, prod email domain stage 1 (#275–#278) |
| `infra/v3.2.0` | 2026-09-29 | `fbb6b5e` | unchanged (web, email, CI) | Dashboard cancel, friendlier emails, admin user list + uninvited sign-ins, static cache-busting, faster deploys (#267–#273) |
| `infra/v3.1.0` | 2026-09-28 | `4421fb0` | unchanged (reporting only) | Operator summary v2, prod web always warm, prod on spicyteetimebooker.com (#262, #263, #265) |
| `infra/v3.0.2` | 2026-09-27 | `18ba1ca` | **changed** (retries) | Retry audit: bounded transient-only retries on the tenant path (#260) |
| `infra/v3.0.1` | 2026-09-27 | `3bba87c` | **changed** (watcher) | Tenant watcher search fix: ForeUP `search()` needs no login (#258) |
| `infra/v3.0.0` | 2026-09-27 | | **changed** | MU-18 stage B: prod booking + watch jobs run the multi-user tenant path (#257) |
| `infra/v2.17.0` | 2026-09-27 | `6b8122b` | unchanged (jobs stay TOML) | MU-18 stage A: prod web app, ACS email, tenant store; all multi-user code in the image (#256) |
| `infra/v2.16.0` | 2026-08-24 | `4462f56` | unchanged | Dependency refresh + dep-comment drift guard (#203–#206) |
| `infra/v2.15.0` | 2026-08-16 | `8342b67` | unchanged | Blind-POST rejection reason tagging (#201) |
| `infra/v2.14.0` | 2026-08-15 | `e6a8abb` | **changed** | T0 blind-POST stagger (#199) |
| `infra/v2.13.0` | 2026-08-09 | `de90316` | unchanged | Dependency + toolchain refresh |
| `infra/v2.12.0` | 2026-08-02 | `a7a1a6c` | unchanged | Log-redaction filter + 0-match search diagnostics |
| `infra/v2.11.0` | 2026-07-18 | `cdf5618` | **changed** | Burst reverted to 3 + server-`Date` logging (#181, #182) |
| `infra/v2.10.0` | 2026-07-15 | `fb2a133` | **changed** | Email-OTP response batch, burst-of-one (#177–#179) |
| `infra/v2.9.0` | 2026-07-10 | `a67eccd` | **changed** | 2026-07-09 scan fix batch + python 3.14 base |
| `infra/v2.8.0` | 2026-06-29 | `21b24cf` | **changed** | Blind-POST fallback rework + scan hardening (#157–#164) |
| `infra/v2.7.0` | 2026-06-23 | `b2c0051` | unchanged | Observability + redaction hardening (#153, #154) |
| `infra/v2.6.0` | 2026-06-23 | | unchanged | Shared-ACR consolidation (infra only) |
| `infra/v2.5.0` | 2026-06-22 | `ddf0112` | **changed** | Blind-POST race feature (#125–#130, #131) |
| `infra/v2.4.0` | | | **changed** | Race pre-warm bundle |
| `infra/v2.2.0` | | | **changed** | Within-window upgrade |
| `infra/v2.1.0` | 2026-06-10 | | **changed** | Multi-day Sat+Sun, cutoff + skip-days live |

## infra/v3.26.0: 2026-12-26 (`main`@`562af5c`)

One web change and a month of Dependabot PRs, cut after a repo triage that found nothing open.
**No booking-behaviour change**: no engine, tenant or infra code changed. The booking jobs do
get a newer HTTP client (httpx 0.29.0); dev ran its 05:50 drop on that lock the same morning
(`5191771`, which differs from the tagged commit by tests and BACKLOG.md only).

- **Link-preview card on the sign-in page** (#396): `og:` and `twitter:` tags plus
  `static/og-image.png`, so a shared link to the site shows a title, a description and an
  image. The tags sit on the sign-in page only and their URLs are absolute, built from
  `public_base_url`. Details: `src/teetime/web/CLAUDE.md`.
- **Runtime dependencies** (#387, #390, #391, #394, #398): httpx 0.28.1 to 0.29.0, idna 3.22,
  cryptography 50.0.2 to 51.0.1, fastapi 0.165.0 to 0.168.4, uvicorn 0.54.0 to 0.58.0,
  authlib 1.9.10 to 1.10.0 (it now ships type information, so the mypy override for it is
  gone), python-multipart 0.0.37, azure-cosmos 4.17.2, azure-identity 1.27.1.
- **Base image** (#386, #393): two `python:3.15-slim` digest bumps.
- **Tooling and CI only**: ruff 0.17.8, mypy 2.5.0, filelock 4.3.0 (#388, #395, #399);
  setup-uv 10.4.2 (#389), azure/login 3.1.1 (#397).
- **Tests** (#400): Google sign-in is covered with a real `id_token`.

## infra/v3.25.0: 2026-11-27 (`main`@`38b3186`)

The same afternoon as v3.24.0, three operator follow-ups and the week's Dependabot PRs. **No
booking-behaviour change**: the race, the search and the upgrade are untouched.

- **A cancel before the tee time is a cancel** (#380; operator: "if a cancel is made before the
  tee time we should know that it's cancelled not used"). v3.24.0 read any reservation gone on
  its own date as played. The rule now turns on the tee time: first seen missing within 60
  minutes before it (`models.CHECK_IN_WINDOW`), or later, is a check-in and the row stays
  booked; first seen missing earlier, the same morning included, is `cancelled(external)` as
  before. Accepted both ways: a cancel in the last hour looks like a check-in, and a check-in
  more than an hour early is written cancelled.
- **Rows v3.24.0 read as played** now need to have been written at or after their tee time.
  Sun 11/15 (gone 70 minutes before a ~09:00 tee time) reads as cancelled again.
- **Used the same day** (#382; operator: "we shouldn't need to wait til the next day"). Tee
  times used counts a tee time from its tee time on; day windows and this month end today.
  A person's own `/history` still starts yesterday.
- **The web cancel refuses a tee time that has started** (#380, a review finding on #379): its
  row is still booked, and a cancel would have found the reservation "already gone".
- **Dependencies**: fastapi 0.163.1 to 0.165.0 (two opt-in limit settings, off by default),
  authlib 1.9.8 to 1.9.10, pydantic 2.14.3 to 2.14.4 (#376, web and config); ruff 0.17.6 (#377)
  and setup-uv 10.4.0 (#375), tooling only.

Details: MULTIUSER_PLAN §7.5 and §8.5; [MULTIUSER_AS_BUILT.md](./MULTIUSER_AS_BUILT.md) "Tee
times used, for the operator".

## infra/v3.24.0: 2026-11-27 (`main`@`58f7753`)

Operator, the same day: "I think your logic to see if past tee times were used is wrong. I'm
pretty sure brad used his tee time this morning" (#379). **No booking-behaviour change**: the
race, the search and the upgrade are untouched; what changes is what the watcher concludes
from a reservation missing on its own date, and how the web reads rows it had already written.

- **Cause.** ForeUP lists upcoming reservations only and drops one at check-in or once its tee
  time has gone. The watcher read two logins without it as a cancel at the course, wrote the
  row `cancelled(external)` and emailed the person. Five played tee times, 2026-11-01 to
  2026-11-27, each first missing between 70 minutes before the tee time and the hour after it.
  Two more rows in those weeks went missing the day BEFORE their date: real cancels.
- **Watcher.** A reservation first seen missing on the row's own date (course-local) or later
  is `PLAY_DAY`: the row stays booked, nothing is written or mailed. One first seen missing
  before the date is still an external cancel.
- **Tee times used and /history.** A row written `cancelled(external)` on its own date or
  later reads as booked and counts as used, so the five need no data change. The dashboard's
  "not seen at course" badge is off from the date on.
- **Accepted cost.** A cancel made on the day of play looks the same as a check-in, so it
  stays booked and counts as used.
- The footer credit line links to spicyals.com (#378).

Details: MULTIUSER_PLAN §7.5; [MULTIUSER_AS_BUILT.md](./MULTIUSER_AS_BUILT.md) "Tee times
used, for the operator".

## infra/v3.23.0: 2026-11-26 (`main`@`16e5c5b`)

Operator request: one page to see every upcoming booking across all accounts, like the one for
past ones (#373), plus the week's Dependabot groups (#371, #372). **No booking-behaviour
change**: one operator-only web page and web-side dependencies; no store, schema, job or infra
change.

- **Upcoming tee times** (`/admin/upcoming`, linked from Users and from Tee times used): every
  person's dates for today and the next 21 days. **Booked** lists each tee time soonest first
  (date, tee time and ranked option, person, course, players, what was asked for, and until
  when the bot still upgrades it); **Still looking** lists the dates with no tee time yet.
  Skipped, cancelled and lost dates are left out.
- Built on each person's own dashboard read, so the two cannot disagree and the span is the
  dashboard's. A ranked request across several courses is a line per course under Still
  looking and one date in the heading's count.
- **Dependencies**: fastapi 0.162.2 to 0.163.1, authlib 1.9.5 to 1.9.8, python-multipart 0.0.33
  to 0.0.34 (#371, web only); pytest-asyncio 1.5.0 and ruff 0.17.5 (#372, tooling only).

Details: [MULTIUSER_AS_BUILT.md](./MULTIUSER_AS_BUILT.md) "Upcoming tee times, for the operator".

## infra/v3.22.0: 2026-11-16 (`main`@`ed1f4be`)

Operator request: one page to see what everyone booked and used, to charge by (#369). **No
booking-behaviour change**: one operator-only web page, no store, schema, job or infra change.

- **Tee times used** (`/admin/bookings`, linked from Users): every person's past dates that
  still held a tee time, in a window (last 30 / 90 / 365 days, this month, last month), with a
  count per person (tee times and players) and each tee time's date, course, time, players and
  how it was booked.
- **What counts**: a tee time is used once its date has passed and it was still booked by the
  bot. Booked-then-cancelled dates are counted apart and listed only with Show cancelled. A
  reservation the bot did not make, and a second tee time still held for one ranked request,
  are listed in grey and not counted.
- Built on each person's own `/history` read (`infra/v3.21.0`), so the two cannot disagree.

Details: [MULTIUSER_AS_BUILT.md](./MULTIUSER_AS_BUILT.md) "Tee times used, for the operator".

## infra/v3.21.0: 2026-11-16 (`main`@`303ced5`)

Operator request: see past bookings per person (#367, #368). **No booking-behaviour change**: web
pages only, no store, schema, job or infra change.

- **History** (`/history`, top-bar link and a "Past dates" button on the dashboard): a person's
  past dates from the last 365 days, newest first, with what they asked for and what became of
  each: booked (tee time and ranked option), cancelled by them or at the course (the tee time it
  had is kept), lost or skipped, with a count per outcome. Until now a date left the site the day
  after it.
- **How** column: for a date that held a tee time, how the reservation came to be, from its
  ownership ledger entry: when tee times opened, found later, upgraded to a better time,
  confirmed later, adopted, or not booked by the bot. One ledger read per such date, eight at a
  time; a failed read blanks that date's How and never the page.
- **Operator**: `/admin/users/{id}` shows the same table as "Past dates".

Details: [MULTIUSER_AS_BUILT.md](./MULTIUSER_AS_BUILT.md) "Booking history".

## infra/v3.20.0: 2026-11-15 (`main`@`573613c`)

The two changes held out of `infra/v3.19.0` (#359, #363). **No booking-behaviour change**: the
tenant commands and their arguments are what prod already ran.

- **Python 3.15** (#359): the image moves `python:3.14-slim` → `3.15-slim` (digest-pinned), and CI's
  setup-python, `requires-python`, ruff's target and mypy's version move with it so every
  environment runs one interpreter. Two lock bumps made 3.15 work: `pip-api` 0.0.34→0.0.35
  (0.0.34's vendored pyparsing imports `sre_constants`, gone in 3.15, so `pip-audit` crashed on
  import; dev-only) and `markupsafe` 3.0.3→3.0.4 (3.0.3 has no cp315 wheel, so the slim image would
  have built it from source and used the pure-Python escaper; found by the PR's reviewer).
- **MU-19** (#363): `compute.bicep` has no `bookingMode` / `watchMode` left. Booking jobs always run
  `tenant-run --event mb0600et --wait`, the watch job `tenant-watch`, the migrate job is
  unconditional, and the jobs read four Key Vault secrets (`TWOCAPTCHA-API-KEY`,
  `TENANT-CREDS-KEYRING`, `ACS-EMAIL-CONNECTION`, `OPERATOR-NOTIFY-EMAIL`). The refs to
  `MB-USERNAME`, `MB-PASSWORD`, `PLAYER1-EMAIL`, `PLAYER1-PHONE`, `PLAYER1-MB-MEMBER` and
  `TEETIME-SKIP-DATES` are gone. Operator approved 2026-11-14 after seven weeks of tenant-path prod
  runs with no rollback. Rollback from here is a redeploy of the previous tag; `infra/v3.19.0` and
  older still reference the six secrets, so they must exist (or be recovered from soft delete)
  before such a redeploy.

**Rehearsal:** dev ran `573613c` from the evening of 2026-11-14: the 05:50 ET booking job on
2026-11-15 ran its full wait and Succeeded, as did every hourly watch run.

**Day of week:** MULTIUSER_PLAN §11 says mode flips deploy Monday–Thursday. This went out on a
Sunday afternoon at the operator's direction, after that morning's drop, which leaves six days
before the next one (Saturday 2026-11-21).

**Deploy:** tag pushed 14:21 ET (the pre-push gate passed on push); approved by Claude on the
operator's "Can yo utake care of all of those. I give you permission for them all" (first approval
call went through); done 14:27 ET. **Verified:** both booking jobs, the watch job and the migrate
job run `teetime:573613c…` with the tenant arguments and exactly the four secrets above;
`teetime-web-prod`'s ready revision (`--0000028`) is on the same image, Running; `/healthz` 200 on
https://spicyteetimebooker.com; the 14:30 ET watch run (first on the new image, `-29912850`)
Succeeded. No web app or job in either environment references the six retired secrets.

**Secret cleanup (same afternoon):** the deploy guard blocks an agent from deleting Key Vault
secrets, so the operator deleted the six from the dev vault and then the prod vault at about
14:48 ET (soft delete). A redeploy of `infra/v3.19.0` or older now needs them recovered first.

## infra/v3.19.0: 2026-11-14 (`main`@`64d7b8b`)

A small catch-up release (#358, #360, #361, #362). **No booking-behaviour change.**

- **Web footer** (#358): the "Spicy Al" credit line on every page.
- **Runtime dependencies** (#360, #362, Dependabot): `pydantic` 2.14.2→2.14.3, `click` 8.5.0→8.5.1,
  `fastapi` 0.162.0→0.162.2, `opentelemetry-api` 1.45.1→1.45.2. All patch releases; none is a
  security fix.
- **Dev tooling** (#361): `ruff` 0.17.3→0.17.4. Not in the image.

**Deliberately NOT in this tag.** The tag sits on `64d7b8b`, two commits behind `main` at release
time. The Python 3.15 move (#359: image, CI, `requires-python`, plus `pip-api` 0.0.35 and
`markupsafe` 3.0.4 in the lock) and MU-19 (#363: the TOML job wiring removed from the Bicep) merged
the same evening and run in dev only. They wait for dev to rehearse an 05:50 ET drop on the new
interpreter, and ship in a later tag on a weekday. Until that tag, prod's jobs still carry the
`bookingMode` / `watchMode` wiring and the six single-user secret refs that `main` no longer has.

**Deploy:** dev deployed `64d7b8b` first (auto, 18:14 ET); tag pushed 18:53 ET (the pre-push
gate passed on push: ruff, format, mypy, tests, `pip-audit` clean); approved by Claude on the
operator's "Can you take care of all these things?" (first approval call went through); done 19:00 ET.
**Verified:** both booking jobs, the watch job and the migrate job run `teetime:64d7b8b…`;
`teetime-web-prod`'s ready revision (`--0000027`) is on the same image, Running; `/healthz` 200 on https://spicyteetimebooker.com; the 19:00 ET watch run
(first on the new image) Succeeded.

## infra/v3.18.0: 2026-11-06 (`main`@`b8b76b9`)

The November 6 repo-triage sweep (#354, #355, #356). **No booking-behaviour change**: the one
runtime bump is `authlib`, imported only by the `web` command (`web/oauth.py`), and the other change
is a CI action. Same risk class as `infra/v3.17.0`.

- **`authlib` 1.9.2→1.9.3** (#355, Dependabot) **then 1.9.3→1.9.5** (#356, by hand the same
  evening: PyPI already had 1.9.4 and 1.9.5 and Dependabot's weekly cadence would have left the gap
  open). Three GitHub advisories, each assessed against how this app uses the library (an OAuth 2 /
  OIDC CLIENT of Google and GitHub; it runs no authlib authorization server):
  - 1.9.3, GHSA-gp2m-377p-m4j3 (high): OIDC web clients could register `javascript:` redirect
    URIs on an authlib SERVER. Server-side code; not exercised here.
  - 1.9.4, GHSA-9qr6-8289-9j56 (medium): the ID-JAG grant resolved the user from `sub` alone.
    Server-side; not exercised here.
  - 1.9.5, GHSA-f7j6-p4qx-gq99 (high): OpenSSH keys with a tab separator and OpenSSH certificates
    were accepted as HMAC secrets in the JOSE layer (`jose/rfc7518/oct_key.py`, the only non-ID-JAG
    code change between 1.9.3 and 1.9.5). ID-token verification goes through this layer, but the
    Starlette client verifies against the provider's JWKS with the algorithms the provider metadata
    allows (RS256), so this is defence in depth rather than a live hole; shipped promptly anyway.
  The locked sdist hash was checked against PyPI. Floor in `pyproject.toml` raised to `>=1.9.5`.
- **CI action** (#354): `astral-sh/setup-uv` 10.3.2→10.3.3 (version manifests now come from the
  Astral mirror with a GitHub fallback). SHA pin verified against the tag.

Every PR ran the full pre-push gate locally, judged by exit code: ruff, format, mypy, 2597 tests,
`pip-audit` clean. The two Dependabot PRs' "Bicep build (advisory)" check was the usual no-OIDC
false alarm.

**Deploy:** dev deployed `b8b76b9` first (auto, 17:37 ET); tag pushed 19:37 ET (gate passed again
on push); approved by Claude on the operator's "yeah deploy it then" at 19:38 ET (first approval
call went through); done 19:44 ET. **Verified:** both booking jobs, the watch job and the migrate
job run `teetime:b8b76b9…`; `teetime-web-prod`'s active revision (`--0000026`) is on the same image,
Running, Healthy; `/healthz` 200 on https://spicyteetimebooker.com; the 19:40 ET watch run (started
mid-deploy) and the 19:50 ET run (first on the new image, `-29900210`) both Succeeded.

## infra/v3.17.0: 2026-11-04 (`main`@`1fa6ab5`)

The November repo-triage dependency sweep (#345, #346, #350, #351, #352). **No booking-behaviour
change**: the runtime bumps are web-only packages plus a patch of `azure-identity` and `pydantic`,
the rest is dev tooling and CI actions. Same risk class as `infra/v3.16.0`.

- **Two CVEs in `main`'s lock, lock-only fix first** (#350): `joserfc` 1.7.5→1.8.0
  (CVE-2026-119284, fix 1.7.6; a transitive RUNTIME dependency via `authlib`, so it IS in the
  image, on the web sign-in path; the 1.7.6/1.8.0 changes are hardening only: JWE/JWS size limits,
  stricter claim and JWK validation) and `msgpack` 1.2.1→1.2.4 (CVE-2026-114613, fix 1.2.3; a
  transitive DEV dependency via `pip-audit`'s cache, not in the image). `pip-audit` failed the gate
  on every open PR, including the two that only touch workflow files, because the advisories were in
  `main`'s lock, not the diffs; neither fix passed alone (each tripped on the other advisory), so both
  landed in one PR, superseding Dependabot's msgpack PR (#349). Dependabot then closed its two
  grouped PRs (#347, #348) and reopened them with fresher versions (#351, #352).
- **Runtime deps IN the image** (#352): `fastapi` 0.151.0→0.162.0, `authlib` 1.9.1→1.9.2,
  `python-multipart` 0.0.32→0.0.33 (web only; FastAPI 0.155/0.160/0.162 list three breaking
  changes, all in `Form()`/parameter-model handling, and the web app declares no FastAPI
  `Form`/`Query`/`Body` parameters: it reads every form through `request.form()`); `pydantic`
  2.14.1→2.14.2 and `azure-identity` 1.26.0→1.27.0 (all jobs; patch and minor, no notes that
  apply). Floors in `pyproject.toml` raised to match.
- **Dev toolchain, NOT in the image** (#351): `pytest` 9.1.1→9.2.0 (surfaces a pytest-10
  deprecation warning from anyio's plugin, third-party, nothing to change here), `pytest-asyncio`
  1.4.0→1.4.1.post1, `ruff` 0.17.1→0.17.3, `mypy` 2.4.0→2.4.1.
- **CI actions** (#345, #346): `astral-sh/setup-uv` 10.3.0→10.3.2, `actions/setup-python`
  7.0.0→7.1.0.

Every Python PR ran the full pre-push gate locally against the fixed `main` (in a scratch worktree
merged with `origin/main`), each judged by exit code: ruff, format, mypy, 2597 tests, `pip-audit`
clean.

**Deploy:** dev deployed `1fa6ab5` first (auto, 18:52–19:02 ET); `pip-audit` run on `main` before
tagging, clean; tag pushed 19:03 ET (gate passed); approved by Claude on the operator's "cut
infra/v3.17.0 and deploy to prod" at 19:04 ET (first approval call went through); done 19:10 ET.
**Verified:** both booking jobs, the watch job and the migrate job run `teetime:1fa6ab5…`;
`teetime-web-prod`'s active revision (`--0000025`) is on the same image, Running, Healthy;
`/healthz` 200 on https://spicyteetimebooker.com; the first watch run on the new image (19:10 ET,
`-29897290`, started as the deploy finished) Succeeded.

## infra/v3.16.0: 2026-10-24 (`main`@`441c69e`)

The repo-triage dependency sweep (#338, #339, #342). **No booking-behaviour change**: the two
runtime bumps are web-only packages (only the `web` command imports FastAPI or Authlib; the booking
and watch jobs never do), the rest is dev tooling. Same risk class as `infra/v3.14.0`.

- **Runtime deps IN the image, web only** (#338): `fastapi` 0.143.0→0.151.0 and `authlib`
  1.8.0→1.9.1; floors in `pyproject.toml` raised to match. FastAPI 0.145 through 0.151 each list a
  "breaking change", all in `Form()` parameter parsing (empty scalars and unselected file inputs
  read as missing, omitted booleans as False, JSON null told apart from an omitted value), plus the
  removal of `openapi_prefix` and the deprecation of `root_path`. The web app reads every form
  through Starlette's `request.form()` and uses none of those, so nothing applies. Authlib 1.9.0
  tightens the OIDC client (nonce, JOSE key/scope/audience validation; a rate-limited token fetch
  raises a catchable error instead of `JSONDecodeError`); the Google sign-in tests pass unchanged.
- **`filelock` 3.32.2→4.2.4** (#342; CVE-2026-112907, CVE-2026-112913, CVE-2026-112940, fix
  4.2.1). Published the morning of the sweep, so `pip-audit` failed the local gate on #338 although
  its CI had been green the day before (as certifi did in v3.14.0). filelock is a transitive DEV
  dependency only (`pip-audit → cachecontrol[filecache]`), not in the image. Lock-only bump, merged
  first; both Dependabot branches were then brought up to date on it and re-gated.
- **Dev toolchain, NOT in the image** (#339): `ruff` 0.17.0→0.17.1.

**Deploy:** dev deployed `441c69e` first (auto, 11:29–11:42 ET); tag pushed 11:43 ET (`pip-audit`
clean at the gate); approved by Claude on the operator's "please create one and then accept the
deployment" at 11:44 ET (the first approval call went through this time); done 11:50 ET.
**Verified:** both booking jobs, the watch job and the migrate job run `teetime:441c69e…`;
`teetime-web-prod`'s active revision (`--0000024`) is on the same image, Running, Healthy;
`/healthz` 200 on https://spicyteetimebooker.com; the first watch run on the new image (11:50 ET,
`-29880950`, started as the deploy finished) Succeeded.

## infra/v3.15.0: 2026-10-23 (`main`@`b4c6b8f`)

The email alignment fix (#340). **No booking-behaviour change**: only how an email is rendered
for the client; the plain-text part every email always had is unchanged, word for word.

- **Why.** The operator saw the cards' values "off by about a space" in Gmail. Every email went
  out text-only (`content.plainText`), its cards align values with spaces, and Gmail renders plain
  text in a proportional font, where "Date:" is narrower than "Tee time:". Measured in Arial: the
  user card's Date value sat two spaces left of Course and Tee time half a space right; the
  operator notice's Id four and a half spaces left, Windows two spaces right.
- **What.** `tenant/email_html.py::html_from_text` derives an HTML part from the finished plain
  text and `AcsEmailClient._send` sends both (`plainText` + `html`). A `  Label:  value` block is
  a two-column table (a continuation line a row with an empty label), the run summary's attempt
  lines a three-column one, everything else a paragraph with its line breaks and indentation. A
  colon followed by one space is never a card row. Text is escaped (the feedback form carries a
  person's own words), URLs become links (a `)` that closes a `(` inside the URL stays in it),
  CRLF input is normalized, the document declares UTF-8, and the markup sets no colour,
  background or font, so clients theme it, dark mode included. Pinned by
  `tests/tenant/test_email_html.py`, whose round trip checks the HTML's words against every
  renderer's output (user, operator, invitation, summary, feedback).
- **Docs.** README notifications, CLAUDE.md Multi-user invariant, `docs/MULTIUSER_AS_BUILT.md`
  MU-11 "The HTML part", MULTIUSER_PLAN §12 MU-11 row.

**Deploy:** dev deployed `b4c6b8f` first (auto, 09:51–09:58 ET); tag pushed 09:59 ET; approved by
Claude on the operator's "put a tag on it so that it goes to prod" and "you can approve" at
10:08 ET, after the auto-mode permission layer blocked the first approval call (as on every
release since v3.10.0); done 10:14 ET. **Verified:** both booking jobs, the watch job and the migrate job run
`teetime:b4c6b8f…`; `teetime-web-prod`'s active revision (`--0000023`) is on the same image,
Running; `/healthz` 200 on https://spicyteetimebooker.com; the first watch run on the new image
(10:20 ET, `-29879420`) Succeeded.

## infra/v3.14.0: 2026-10-22 (`main`@`2640b1f`)

The dependency + toolchain refresh. **No booking-behaviour change**: nothing touches slot selection,
burst size, timing or any T0 decision path (same risk class as `infra/v2.13.0`, the previous
dependency refresh). Dev had run these dependencies in dry-run since 2026-10-16, through the
Oct 17 and Oct 18 drops.

- **Runtime deps IN the image** (#331, #334): `pydantic` 2.13.5→2.14.1 (`pydantic-core`
  2.46.5→2.50.1, `typing-inspection` 0.4.2→0.4.4), `fastapi` 0.141.1→0.143.0, `cryptography`
  50.0.1→50.0.2, `azure-identity` 1.25.3→1.26.0, `aiohttp` 3.14.3→3.14.5. Floors in
  `pyproject.toml` raised to match.
- **`certifi` 2026.7.22→2026.10.19** (#336, PYSEC-2026-4320). Certifi before 2026.10.18 trusted the
  `emSign ECC Root CA - G3` root, whose eMudhra intermediates had compromised private keys; an
  on-path attacker with one could impersonate any host to a client using the bundle (every ForeUP,
  ACS and Cosmos call goes through it). The advisory was published after the last merge, so
  `pip-audit` blocked the FIRST `infra/v3.14.0` push at the pre-push gate (the gate doing its job,
  as in #293). The lock-only bump merged and dev-deployed first; the tag was re-cut on the new
  `main`. Lock-only, like #293: certifi is transitive (`httpx`) and Dependabot keeps tracking it.
- **Dev toolchain, NOT in the image** (#332, #335; `uv sync --no-dev` excludes it): `ruff`
  0.16.9→0.17.0, `mypy` 2.3.1→2.4.0. CI: `setup-uv` 10.2.0→10.3.0 (#333).

**Deploy:** dev deployed `2640b1f` first (auto, 09:04–09:10 ET); tag pushed 09:22 ET (the first
push, on `29a58db`, was blocked by the pre-push gate's `pip-audit` at 08:59 ET, see the certifi
bullet); approved by Claude on the operator's "can we tag and deploy prod then do the doc update?"
and "you can" at 09:30 ET, after the auto-mode permission layer blocked the first approval call;
done 09:37 ET. **Verified:** both booking jobs, the watch job and the migrate job run
`teetime:2640b1f…`; `teetime-web-prod`'s active revision (`--0000022`) is on the same image,
Running; `/healthz` 200 on https://spicyteetimebooker.com; the first watch run on the new image
(09:40 ET, `-29877940`) Succeeded.

## infra/v3.13.0: 2026-10-08 (`main`@`69b4a2f`)

**Booking behaviour unchanged for everyone who sets no cutoff on a booking.** Hours after v3.12.0
made the cutoff per person, the operator wanted it per booking: "Friday at noon for Saturday and
Friday at 4 PM for Sunday, or Thursday, whatever."

- **A cutoff per booking** (#327, the store half). `StandingRule.booking_cutoff` and a one-off's
  `RequestRow.booking_cutoff`; `semantics.resolve_cutoff` is the one order both stores and the
  materializer use: the booking's own → the person's → the site default. A rule row carries no
  copy (it follows its stored rule), so a rewrite that skips a leased row can never go stale and
  let the person's next save clobber the rule's cutoff. `TenantStore.rewrite_rule_cutoff` moves a
  rule's live rows when its cutoff changes and runs first on every materializer walk, so a skipped
  row converges by itself; a reactivated row is judged against its fresh instant. Cosmos: an
  optional field on rule and row docs, no index change, no migration. Two review rounds.
- **"Stop looking" pickers** (#328, the web half). The weekly and one-date forms and a
  single-window rule's edit form carry the same Time + Day pickers as Your account, opening on "my
  account's cutoff". One cutoff per ranked group. The rules page says "stops looking 12 PM the day
  before" for a rule with its own; **Dates has an Until column** with each date's cutoff on the
  course's clock; Your account's save says when a booking with its own cutoff was left alone;
  "Re-request this date" after a cancel keeps the cancelled booking's own cutoff. Two review rounds.
- **Inactive weekly bookings fold away; the one-date hint names the day** (#329). Deactivated
  rules sit inside a closed "Inactive weekly bookings (N)" disclosure, still there to reactivate
  (rule deletion stays in BACKLOG); with script the pickers say "that's Friday, Oct 2, 4 PM" on
  the one-date form and "that's Thursday, 4 PM" on the weekly one.

**Deploy:** dev deployed `69b4a2f` first (auto, 21:51–21:57 ET); tag pushed 22:01 ET; approved by
Claude on the operator's "looks great, can we tag it and do a prod deployment now?" at 22:02 ET;
done 22:08 ET. **Verified:** both booking jobs, the watch job and the migrate job run
`teetime:69b4a2f…`; `teetime-web-prod`'s active revision (`--0000021`) is on the same image,
Running; `/healthz` 200 on https://spicyteetimebooker.com; the first watch run on the new image
(22:10 ET, `-29858530`) Succeeded. **First exercise:** a weekly or one-off booking saved with its
own "Stop looking" cutoff keeps it past a change on Your account; Dates shows every date's Until.

## infra/v3.12.0: 2026-10-08 (`main`@`ea796fe`)

**Booking behaviour unchanged for everyone who leaves the cutoff alone.** Checking what a friend
was mailed for his Sun Oct 11 booking (the user email, while the operator got the operator notice)
led to the next one: the "Upgraded" email a later watcher upgrade would send was a bare card, and
the operator asked that it read as the good news it is, and that the time until which the bot
keeps looking be the person's own choice.

- **The upgrade email reads as good news** (#325). Subject "Upgraded: <course> <when>", body "Good
  news! We got you a tee time closer to what you asked for.", the card names the new tee time with
  the old one beside it ("8:00 AM (was 9:30 AM)"), and every booking email carries "We'll keep
  checking for a better time until 4 PM on Saturday, October 10." ("an even better" after an
  upgrade) after the card, when the event knows the cutoff. The deadline is the ROW's own cutoff, so it is right for whatever the person set.
- **The booking cutoff is per person** (#325). Your account has a "Booking cutoff" form (`POST
  /me/cutoff`: a time on the hour, and the day of / the day before / N days before); unset means
  the site default, 4 PM the day before. `User.booking_cutoff` is what both stores compute a new
  row's `cutoff_at` from, and saving it rewrites the person's live rows (pending and booked, from
  today on), so a later cutoff re-opens upgrades for a date already past the old one; a row the
  watcher holds at that moment keeps the old instant until the next save and the page says so. The
  materializer ticks each rule under its owner's cutoff and the watcher derives the engine's
  cutoff from the row, never from the site default. Pages word the viewer's own cutoff, emails the
  row's. Reviewed adversarially (approved; the Cosmos IfMatch race on the rewrite became a
  reported skip with a test).
- A CI note: the operator's GitHub account was suspended from Oct 6 to Oct 8, so the PR sat with
  no checks until reinstatement; pushes themselves kept working.

**Deploy:** dev deployed `ea796fe` first (auto, 16:00–16:07 ET); tag pushed 16:43 ET; approved by
Claude on the operator's "lets do the prod tag and release yeah" at 16:46 ET; pass 1 skipped, pass 2 + migrations green, done 16:50 ET. **Verified:** both
booking jobs, the watch job and the migrate job run `teetime:ea796fe…`; `teetime-web-prod`'s
active revision is on the same image, Running; `/healthz` 200 on https://spicyteetimebooker.com;
the first watch run on the new image (16:50 ET, `-29858210`) Succeeded. **First exercise:** the next watcher upgrade mails the new wording; a person who sets a cutoff on
Your account sees their dates move onto it at once.

## infra/v3.11.0: 2026-10-06 (`main`@`ae9345e`)

**Booking behaviour unchanged.** The first tee time the watcher booked for a friend (Sun Oct 11
08:52, found 12:51 UTC on Oct 6 after his release-day miss) produced two thin emails: his said
"You're booked at Mangrove Bay on Sun Oct 11." and the operator's named the same date and nothing
else. `WatchRunner._notify` built the event from the row as READ this run, whose booked tee time
is still empty for a row the engine has just booked.

- **A watcher booking's emails name the tee time** (#323). BOOKED / UPGRADED events take the tee
  time (course-local) and reservation id from the outcome's `booking`; an upgrade also carries the
  old tee time. The user's email is now the same as the 06:00 run's (one renderer; the operator
  confirmed that is what he wants).
- **The operator booking notice carries the whole request** (#323; operator: "all the context I'd
  want is in the email"). Tee time with the ranked choice it landed in ("2nd choice", "outside
  every window"), "Asked for" (party, price cap), the numbered windows, how, the course's
  reservation id, the cutoff "(the watcher keeps upgrading until then)", and the send time on the
  course's clock instead of UTC. Each line only when the event carries it. `UserEvent` grew
  `windows` (replacing the miss card's `window` + `extra_options`), `max_price`,
  `previous_tee_time` and `course_timezone`, filled by both the watcher and the booker.
- Reading the logs: ForeUP's `start_front` slot id is `YYYYMMDDHHMM` with a ZERO-INDEXED month
  (`202609110852` = Oct 11 08:52). The bot never decodes it (it reads the `time` field and posts
  the id back), so nothing ever depended on this; it only matters to a human reading the
  `book POST for slot …` line.

**Deploy:** dev deployed `ae9345e` first (auto, 09:29–09:35 ET); tag pushed 09:36 ET; the
permission layer blocked Claude's first approval of the prod deployment again, the operator said
"you can approve it", approved 09:42 ET; pass 1 skipped, pass 2 + migrations green, done 09:48 ET.
**Verified:** both booking jobs and the watch job run `teetime:ae9345ee…`; `teetime-web-prod`
revision `--0000019` on the same image, Running; `/healthz` 200 on https://spicyteetimebooker.com;
the first watch run on the new image (09:50 ET, `-29854910`) Succeeded. **First exercise:** the
next tee time the watcher books or upgrades mails the user the full tee time and the operator the
new notice.

## infra/v3.10.0: 2026-10-04 (`main`@`08c6fe8`)

**Booking behaviour CHANGED: the early blind POST fires at -369 ms.** ForeUP's clock lead has
been shrinking: a -500 ms POST was accepted until about 2026-09-28, -400 was accepted Oct 1–3, and
on Oct 4 two POSTs 1 ms apart straddled the flip: -396 → `gone[too_early]` (server `Date`
09:59:59), -395 → BOOKED (10:00:00). That `too_early` cost one row (window 07:00–08:00, Sun Oct 11)
its rank-0 slot; its T0 POST then found 07:37 "Time not available." and the fallback search saw
nothing before 08:30 four seconds after open, while a week earlier an 08:07 was still free 27 s
after open. The early block was most likely not online at all (the Oct 3 Flamingo Swing Classic
morning showed the same shape: nothing before 14:00 at open), so the better rung would probably not
have saved that row, but the clock problem is real and recurs. Operator: -369.

- **First rung `-400` → `-369`** (#318). `early_arrival_ms = 369`, `blind_post_stagger_ms =
  [-369, 0]` in the code defaults (the tenant booker reads these) and both shipped configs; burst
  stays 2. The docs-consistency sweep now treats `-400/0` as a retired ladder. The lead has been
  moving ~100 ms a week; if -369 logs `gone[too_early]`, move it later again, or build the pre-T0
  clock probe (BACKLOG).
- **Per-POST round trip logged** (#319). The diagnostic line ends with `(answered in <n>ms)`:
  whether the T0 rung could ever be skipped once the early rung has booked, without waiting,
  depends on ForeUP answering inside the stagger gap, and nothing measured that (a laptop GET
  sees ~0.6–0.9 s to first byte). Over the last 60 days 7 of 17 drops booked two or three and
  cancelled the extras, which the operator wants to avoid without giving up the hedge's latency;
  the next drops decide.
- **Dev sends no email unless its booker fails** (#317). A dry-run environment logs every user
  event (kind + row id) and mails no one, operator included; the booker's summary goes out only on
  a non-zero exit; a feedback report on a dry-run site files its issue but logs the email. The
  invitation email is the one exception. Replaces the one-day redirect-to-operator from the
  2026-10-03 fix.

**Deploy:** tag pushed 14:08 ET; approved by Claude at 14:50 ET on the operator's "you can approve
it" (the first approval attempt was blocked by the permission layer and handed to the operator);
pass 1 skipped, pass 2 + migrations green, done 14:57 ET. **Verified:** both booking jobs and the
watch job run `teetime:08c6fe8…`; `/healthz` 200 on https://spicyteetimebooker.com;
`teetime-web-prod` revision `--0000018` on the same image; the first watch run on the new image
(15:00 ET, `-29852340`) Succeeded. **First exercise:** Monday's 05:50 run (for Mon Oct 12) shows the -369 rung
and the round trip on the per-POST lines; the first contested morning is Saturday Oct 10 (for
Sat Oct 17).

## infra/v3.9.0: 2026-10-02 (`main`@`68c4b8c`)

**Booking behaviour unchanged.** The afternoon's operator requests, all web and email.

- **The miss email** (#307). When the 06:00 run cannot book the release-day date the person now
  gets "No tee time yet": why it usually happens (the course blocked the morning for an event or
  an outing), what the watcher will do until the real cutoff ("before 4 PM on Friday, October 9"),
  honest odds, a consoling one-liner, signed "— Spicy's helper". A booking-service failure says
  "This one was on our side". No more `Details: no_inventory` in user mail.
- **"Course username" explained** on the Connect form (#309): your login at the course, not
  necessarily the email you use here.
- **An operator page per person** (#310, #312): the email in `/admin/users` links to
  `/admin/users/{id}`: sign-in, Connected Courses (status, login, snapshot age, default price),
  weekly bookings, and the next 21 days with what they asked for, status and the booked tee time.
  Read-only, never a course login.
- **Your account** (#311, #314): your name next to Sign out opens `/me`, where you set your own
  name (the invite's or the sign-in's name is only the default); it is how the emails greet you and
  how the operator sees you.
- **Sign-in page note for non-Gmail addresses** (#313): make a Google account on the invited
  address ("Use my current email address instead"), then Continue with Google.

**Deploy:** tag pushed 13:27 ET, approved by Claude on the operator's request ("ok go ahead and
cut v3.9.0 to prod"); pass 1 skipped, pass 2 + migrations green, done 13:34 ET. **Verified:** both
booking jobs, the watch job and `teetime-web-prod` (revision `--0000017`) run `teetime:68c4b8c…`;
`/healthz` 200 on https://spicyteetimebooker.com; the first watch run on the new image (13:40 ET, `-29849380`) Succeeded. **First exercise of the
miss email:** the next release-day miss (a `MISSED_DROP` from the 05:50 run).

## infra/v3.8.0: 2026-10-02 (`main`@`f38f481`)

**Booking behaviour CHANGED: the T0 blind burst is two POSTs.** Since the 2026-09-30 ladder change
the -400 ms POST (the rank-0, best slot) won consistently, so the second early POST at -250 ms
bought nothing and only produced a surplus reservation to cancel. Operator directive 2026-10-02:
"one 400 ms early and one right at the time window."

- **Burst 3 → 2, ladder `-400/-250/0` → `-400/0`** (#305). `blind_post_max_count = 2` and
  `blind_post_stagger_ms = [-400, 0]` in the code defaults (the tenant booker reads these) and both
  shipped configs; `early_arrival_ms` stays 400. A one-account drop now pre-solves 4 CAPTCHA tokens
  (burst 2 + reserve 2, was 5) and the per-course blind-account cap `C // burst` rises (C = 6 → 3
  accounts, was 2). Trade-off: the hedge is two slots, not three, and if ForeUP's clock drifts and
  -400 goes `too_early` again the T0 POST is the only hedge, so watch the per-POST line on the first
  drops. The docs-consistency sweep now treats `-400/-250/0` as a retired ladder.
- **Time pickers list only the course's tee-sheet hours** (#306; operator: "no reason to show 4 AM
  or 9 PM; per course"). Every From/To bound on the booking forms is a list of quarter hours inside
  `courses/names.py::COURSE_TEE_SHEET_HOURS` (Mangrove Bay 6:30 AM–7:00 PM from a live look at the
  October sheet plus summer headroom; Sydney Marovitz 6:00 AM–7:00 PM, an unobserved assumption; no
  entry = the whole day). With script each option row follows the course chosen on that row; without
  it the list spans the person's courses and the server refuses a window outside the chosen course's
  hours with a 400 naming the course, its hours and the picked times (every create/edit path,
  checked before any write).
- Also in: ruff 0.16.9 (#304).

**Deploy:** tag pushed 11:45 ET, approved by Claude on the operator's request ("ok yes, it's ready
to go to prod"); pass 1 skipped, pass 2 + migrations green, done 11:53 ET. **Verified:** both booking
jobs, the watch job and `teetime-web-prod` (revision `--0000016`) run `teetime:f38f481…`;
`/healthz` 200 on https://spicyteetimebooker.com; the first watch run on the new image (12:00 ET, `-29849280`) Succeeded; the 11:50 ET run (`-29849270`) was the last on `b1610f8`. **First exercise of the
two-POST burst:** the next release drop (Sat 2026-10-03 05:50 ET job for 10/10); look for exactly
two `blind-POST sent` lines (`-400` and `+0`) and no `gone[too_early]` on the -400 POST.

## infra/v3.7.0: 2026-10-02 (`main`@`b1610f8`)

**Booking behaviour unchanged.** Everything here came from watching the first new user connect
Mangrove Bay, book a date inside the 7-day window and cancel it (2026-10-01).

- **The operator hears about every booking** (#301). The 06:00 run's summary already listed its
  bookings, but a tee time the WATCHER booked in the afternoon reached only the user. `tenant-watch`
  now sends one short operator email per booking or upgrade (`[TeeTimeBooker · PROD] Booked:
  <name> · Mangrove Bay Sat Oct 4 at 9:07 AM`), after the user's own mail and even when the user
  cannot be mailed; the booker stays copy-free (pinned by an AST test).
- **The cancel email no longer holds the page** (#301). Prod logs for 9/28–10/01 put the ForeUP
  `DELETE` and the ACS `202 Accepted` within one second on every cancel and ACS `Succeeded` 2–6 s
  later, so the "minutes" the user saw are downstream of ACS; the page used to wait for that poll
  before redirecting and now spawns the send as a background job. Every ACS success line logs its
  send-to-Succeeded duration.
- **Connected Courses** (#302): a connected course leaves the Connect dropdown (with every course
  connected the form gives way to a pointer to Re-verify); the form says it uses the login you
  ALREADY have at the course (it creates no account) and links the course's own booking site to
  create one first; every course states its release cycle, derived from its `ReleasePolicy` and
  the configured cutoff ("Tee times open 7 days ahead, at 6:00 AM Eastern. For first pick of the
  tee sheet, book a date 7 or more days out …"), on its card, under the Connect form and above
  both booking forms.

**Deploy:** tag pushed 00:05 ET, approved by Claude on the operator's request ("please merge to
prod yes"); pass 1 skipped, pass 2 + migrations green, done 00:10 ET. **Verified:** both booking
jobs, the watch job and `teetime-web-prod` (revision `--0000015`) run `teetime:b1610f8…`;
`/healthz` 200 on https://spicyteetimebooker.com; the first watch run on the new image (00:20 ET,
`-29848580`) Succeeded (`dry_run=False`, Cosmos `prod`, 3 rows, 2 searches, no errors). **First
exercise of the operator copy:** the next time the watcher books between runs (the 06:00 run keeps
its summary).

## infra/v3.6.0: 2026-09-30 (`main`@`69abc3a`)

**Booking behaviour CHANGED: the T0 blind-POST ladder.** On 2026-09-29 and 2026-09-30 the -500 ms
POST (the rank-0, best slot) was refused before the release: `Booking for <date> starts at <date>
6:00am (EDT)`, server `Date` 09:59:59, logged `gone[unknown]`, and the booking went to the
second choice. Through 9/28 every POST, -500 included, reached ForeUP at 10:00:00 by its clock
(it had run ~0.5 s fast; our NTP offset and fire drift stayed within a few ms). Changes:

- **Ladder -500/-250/0 → -400/-250/0**, `early_arrival_ms` 500 → 400 (operator decision; the
  `SchedulerConfig` defaults the tenant booker uses, plus `container.toml` / `example.toml`).
  Watch the per-POST line: `blind-POST sent -39Xms (planned -400ms) … → BOOKED` means -400 now
  lands after the open; `→ gone[too_early]` means move it later again (#298).
- **`too_early` rejection reason:** that ForeUP body is tagged `too_early`, and the operator
  summary email says "rejected: too early (before the booking window opened)" instead of
  "reason unknown" (#298).
- **Website:** "How the bot picks your tee time" on both booking forms: a timeline + worked
  8:00-10:00 example (9:00, 9:07, 8:52, ...) computed from the real tee grid and pinned to the
  engine's order; the cutoff is worded from the config (#299).
- **Full repo scan fix batch** (#292–#297): one invite per address, the Enable notice, a throttled
  audit write for rejected sign-ins, the Uninvite vs first-sign-in races (claim-first Cosmos bind);
  every ACS / GitHub-issue / OAuth / background-job failure logged with its reason, public issue
  diagnostics without the login-failure count; stale stubs, docstrings, Bicep comments; CI token
  read-only, web env ↔ `webapp.bicep` parity test, Python 3.14 floor; **Log Analytics daily cap
  0.5 GB/day** (normal ingestion < 10 MB/day); urllib3 2.8.0 (3 CVEs) with `pip-audit` in the
  pre-push hook (#293).
- **Deploy hygiene** (#296 + a repo setting): the `prod` environment accepts only `main` and
  `infra/v*` tags, and `deploy-prod`'s first step refuses a commit that is not on `main`; deploy
  jobs have 60-min timeouts and one concurrency group per env. This release is the first deploy
  through that guard (it passed).

**Deploy:** tag pushed 13:19 ET, approved by Claude on the operator's request, pass 1 skipped
(AcrPull grant exists), pass 2 + migrations green. **Verified:** both booking jobs, the watch
job and `teetime-web-prod` (revision `--0000014`) run `teetime:69abc3a…`; `/healthz` 200 on
https://spicyteetimebooker.com, which serves the new `base.css`; the prod workspace's
`dailyQuotaGb` reads 0.5; the first watch run on the new image (13:30 ET, `-29846490`) Succeeded
(`dry_run=False`, Cosmos `prod`, 1 row, 1 search, no errors). **First exercise of the new ladder:**
the next 06:00 ET booking run (Thu 2026-10-01; Saturday's drop is 2026-10-03).

## infra/v3.5.0: 2026-09-29 (`main`@`8466ad1`)

Booking behaviour is unchanged: website only.

- **Instant responses + click feedback** (#288). Invite, Resend invite and Report a bug / Request a
  course respond at once; the email (and the GitHub issue) are sent by a background job after the
  response (`web/background.py`), because awaiting ACS's delivery polling hung the page 5-20 s.
  Every button answers a click: a submitted form's buttons disable and the clicked one shows a
  spinner, button-styled links get the spinner, everything has a pressed look without script; the
  busy state clears on any return to the page and after a 30 s safety timeout. The notices say what
  to do if an email does not arrive; a report that reached no one logs an ERROR. Fixed on the way:
  the audit key `emailed` was always stored as `***` (redaction masks any key containing "mail");
  it is now `sent`.
- **Uninvite** (#289). A still-Invited person on `/admin/users` gets Uninvite (a confirm
  disclosure); `TenantStore.delete_invited_user` removes only a never-bound invite (Cosmos: IfMatch,
  so a racing first sign-in wins); a signed-in person is Disabled instead.

Verified after the deploy (run 36632022361, 6 min 46 s, pass 1 skipped): both booking jobs, the
watcher and the web on `teetime:8466ad1`; the web's sender still `hello@spicyteetimebooker.com`;
`/healthz` 200; the live `/static/app.js` (versioned link) carries the button safety timeout; the
first watch run fully after the deploy (17:30 ET) succeeded on the new image.

## infra/v3.4.0: 2026-09-29 (`main`@`f149142`)

Booking behaviour is unchanged: everything here is the website, user email or the deploy pipeline.

- **Dashboard "Checked" column dropped** (#279).
- **Prod mail comes from "Spicy's Tee Time Booker" <hello@spicyteetimebooker.com>** (#280). The
  ACS customer-managed domain is linked and the `hello` sender added: stage 2 of AZURE_PLAN
  §10.10.
- **Report a bug + Request a course** (#281): both email the operator. The accounts page is now
  "Connected Courses".
- **Deploy retries starting the migrate job** (#282). It follows an already-Running execution
  instead of starting a second one, and a failed status poll costs one poll, not the deploy.
- **Report a bug moves to the top bar**, next to Sign out (#283).
- **Bug reports carry diagnostics** (#284), plus a CI guard against committed merge-conflict
  markers.
- **Site reports are also filed as anonymized issues in this public repo** (#285).

Verified after the deploy (run 36622553035, 5 min 38 s, pass 1 skipped): both booking jobs, the
watcher and the web app on image `teetime:f149142`; the web app's env has
`ACS_EMAIL_SENDER=hello@spicyteetimebooker.com` and
`GITHUB_ISSUES_REPO=wardcrazy01894/TeeTimeBooker`, with the token from the `GITHUB-ISSUES-TOKEN`
secret; the ACS domain shows Domain, SPF and DKIM Verified and the `hello` sender "Spicy's Tee
Time Booker" is present; `/healthz` 200.

## infra/v3.3.0: 2026-09-29 (`main`@`be66b5a`)

Booking behaviour is unchanged. (This section was written late, with v3.4.0's; the facts are from
the deploy run and the verification done at the time.)

- **Dashboard polish** (#275). The header no longer shows the sign-in subject ID (operators see it
  on `/admin/users`); a user with no course gets a "Start here" card with a large **Connect a
  course** button; the `/accounts` page is named "Connected courses" (capitalized to "Connected
  Courses" in v3.4.0).
- **Invitation email + Resend invite** (#276). Invite on `/admin/users` emails "You're invited to
  Spicy's Tee Time Booker!" (operator-approved wording); still-invited people get a Resend button.
- **Prod customer-managed email domain, stage 1** (#277). `spicyteetimebooker.com` created on the
  prod ACS email service (not yet linked; mail still from the azurecomm.net address). Its DNS
  records then went into Cloudflare and verified the same day (AZURE_PLAN §10.10); stage 2 shipped
  in v3.4.0.
- **Dashboard Cancel button** (#278) looks like the Dates page's, and still confirms.

Verified after the deploy (run 36611229843, 6 min 26 s, pass 1 skipped): both booking jobs, the
watcher and the web on `teetime:be66b5a`; `/healthz` 200; the web's sender still
`DoNotReply@<…>.azurecomm.net` (unchanged, as intended); the `spicyteetimebooker.com` domain present
as `CustomerManaged` with its Domain/SPF/DKIM/DKIM2 records to add.

## infra/v3.2.0: 2026-09-29 (`main`@`fbb6b5e`)

Booking behaviour is unchanged: everything here is the website, user email or the deploy pipeline.

- **Emails show the course's wall clock** (#267). Stored tee times (Cosmos returns UTC) were
  mailed raw, e.g. a cancel email said 12:30 PM for an 8:30 AM EDT booking.
- **Booking form pickers** (#268). Players is a 1-4 button row; the date is a month calendar paged
  side to side, over the native date input (works with script off).
- **Cancel from the dashboard + friendlier emails** (#269). A booked tee time has a "Cancel…"
  disclosure on the dashboard. The internal `TTB:` confirmation id is gone from the dashboard and
  user email. The booked email lays out course / date / tee time and signs off with a random golf
  one-liner; the cancel email closes with "Hope to see you back on the course soon."
- **Static cache-busting** (#270). CSS/JS links carry a content hash and static files are served
  `Cache-Control: no-cache`, so a deploy can no longer leave browsers on stale files.
- **Faster deploys** (#271). Deploy pass 1 (the bootstrap image) is skipped once the environment's
  AcrPull grant exists (fail-safe); dev deploys went ~11 → ~6 min, and the web app and jobs no
  longer sit on the placeholder image during a deploy. This is the first prod deploy with it.
- **Admin user list** (#272) and **uninvited sign-in attempts** (#273) on `/admin/users`:
  everyone invited with status, provider, courses, weekly and upcoming bookings and a per-row
  Disable/Enable; and who tried to sign in uninvited (verified emails, attempts, first/last try,
  kept 90 days after the last try) with an Invite button. New Cosmos `global` doc type
  `rejected_signin` (per-item TTL); no index or Bicep change.

Verified after the deploy (run 36592990239, 6 min 5 s): `Detect bootstrap need` found the prod
MI's AcrPull grant and pass 1 was skipped; both booking jobs, the watcher and the web app (min
replicas 1) on image `teetime:fbb6b5e`; `/healthz` 200 on the apex; `/login` links
`/static/base.css?v=…` and `/static/app.js?v=…`, and static files carry `Cache-Control:
no-cache`; the first watch run fully after the deploy (12:00 ET) succeeded on the new image.

## infra/v3.1.0: 2026-09-28 (`main`@`4421fb0`)

- **Operator summary v2** (#262). The booking run's operator email names each person, shows every
  POST of the burst (tee time, send offset from T0; kept / cancelled extra / rejected with reason /
  UNCERTAIN / unconfirmed), lists PROBLEMS first and counts them in the subject, and tags the
  subject with the environment (`[TeeTimeBooker · PROD]`). Booking behaviour is unchanged: the
  recorder now also keeps `SlotGoneError` rejections, for the report only.
- **Prod web always warm** (#263). `webMinReplicas = 1` in prod (dev 0): no more ~30 s
  scale-from-zero cold start; ~$5.83/month idle (AZURE_PLAN §9). The killswitch still forces 0.
- **Prod on https://spicyteetimebooker.com** (#265; #264 auto-closed when its stacked base was
  deleted). Apex + `www` bound SNI to ACA managed certificates (created by the AZURE_PLAN §10.9
  runbook the same day); `www` and the old `teetime-web-prod.wittydesert-02f9f0cd…` host 301 to the
  apex (canonical-host redirect, so OAuth state lives on one host). Google OAuth client lists the
  new callback; the old one is kept.

Verified after the deploy: web `minReplicas 1` with one replica running; `/healthz` 200 on the
apex; `www` and the old host 301 to the apex; certificate `CN=spicyteetimebooker.com` (DigiCert
GeoTrust, valid to 2027-03-28); `/login/google` sends `redirect_uri=https://spicyteetimebooker.com/auth/google/callback`;
both booking jobs and the watcher on image `teetime:4421fb0`.

## infra/v3.0.2: 2026-09-27

**Retry audit** (#260, operator request). Two real bugs fixed: (1) the booker's WRITE #2 retry never
fired against Cosmos, because `CosmosTenantStore.record_outcomes` wraps even a transient 503 in an
`ExceptionGroup` and the runner (and the watcher's `_write`) treated any group as a refusal, so one
blip lost a booked row's ownership record; both now retry when every error in the group is
transient; (2) the web connect / re-verify login probe was being replayed by the adapter's
transport retry despite §8.4, and is now single-attempt (`set_transport_retries(0)` on the probe
adapter only). Added bounded, transient-only retries (`tenant/retry.py`): the booker's READ #1 and
claim (only while the retry finishes before the race window; never inside it), the watcher's reads,
materializer tick and outcome writes, one retry for a group's shared search (a 429 still aborts),
2captcha submit (poll budget unchanged, key never in messages) and `tenant-migrate`'s
`initialize()`. Never retried: ForeUP `book()`, the login probe, leases, snapshot writes.

## infra/v3.0.1: 2026-09-27

**Tenant watcher search fix** (#258). Since the tenant watcher went live (dev at MU-17, prod at
`infra/v3.0.0`) every one of its shared, unauthenticated searches failed with `RuntimeError`:
`ForeUpAdapter` built its HTTP client only inside `authenticate()`. The watcher therefore could not
see open tee times to book a missed date or upgrade (its reconcile check-ins still ran); the 05:50
booker and the web log in first and were unaffected. `search()` now creates the client on first
use; `book()` still raises `AuthError` without a login, and `list_reservations()` still refuses on
a client that only a search built (a new `_search_only_client` flag), so the layer-2 pre-book guard
can never read an empty cache as "no bookings".

## infra/v3.0.0: 2026-09-27

**MU-18 stage B** (#257, MULTIUSER_PLAN §11 step 7, AZURE_PLAN §10.8). **Booking-behaviour change:**
prod's two booking jobs run `tenant-run --event mb0600et --wait --dry-run false` and the watch job
runs `tenant-watch --dry-run false` every 10 minutes, over the shared Cosmos `prod` database, with the
Manual `teetime-migrate-prod` job created and run by CI after deploy pass 2. Crons and timeouts are
unchanged (`50 9 * * *` / `50 10 * * *`, 1200 s; `*/10 * * * *`, 300 s). The operator connected the
Mangrove Bay account, saved the Sat + Sun weekly booking and adopted the TOML bot's live
reservations as owned (MU-16b) before the tag, and again right after the deploy. The one-account
tenant run fires the same slots at the same offsets with the same token budget as the TOML `run`
(`test_single_account_run_matches_todays_burst`). Rollback: set both modes back to `toml` and tag.

## infra/v2.17.0: 2026-09-27 (`main`@`6b8122b`)

**MU-18 stage A** (#256, MULTIUSER_PLAN §11 step 5, AZURE_PLAN §10.8). Prod gets the web app
(`teetime-web-prod`, Google sign-in), ACS email and the shared Cosmos endpoint (`prod` database),
while the booking and watch jobs stay on the TOML path (`run --wait` / `watch`). The image also
carries every multi-user change to the shared engine since `infra/v2.16.0` (the SharedCaptchaPool
refactor MU-2, the widened Mangrove Bay grid + allowlist hook MU-3, the E5/E6/E7 hooks MU-4), each
built behaviour-preserving for the TOML path and pinned by tests. Operator prerequisites (the five
prod Key Vault secrets, Key Vault Secrets Officer for the CI SP, the prod redirect URI on the
Google client) were in place before the tag.

## infra/v2.16.0: 2026-08-24 (`main`@`4462f56`)

The **dependency refresh + dep-comment drift guard** (#203/#204/#205/#206). **NO booking-behavior
change** — nothing touches slot selection, burst size, stagger offsets, timing, or any T0 decision
path (same risk class as `infra/v2.13.0`, the previous dependency refresh).

**Runtime dep IN the image:** `idna` 3.18→3.19 (#204) — transitive via httpx/anyio, never imported
directly, and NOT security-driven: the CVE-2026-45409 boundary is **3.15**, which prod cleared two
releases ago. **NOT in the image** (`uv sync --no-dev` excludes the PEP 735 dev group; setup-uv is a
CI runner action only): `astral-sh/setup-uv` 9.0.0→10.0.1 (#203 — a MAJOR bump; v10 disables the
cache on sensitive events, and it is used only in `ci.yml`), `ruff` 0.16.2→0.16.3 and `mypy`
2.3.0→2.3.1 (#205).

**Docs/tests only (#206):** the `idna` comment in `pyproject.toml` asserted "Floor now tracks the
locked version (3.18)" while sitting above `idna>=3.19` — false the moment it merged, and the
**second** drift of that same claim (cleaned in #106, re-drifted by #197/#204). Dependabot bumps
that floor on every idna release, so ANY version literal in the comment is stale by construction;
the comment now names **no** tracking version and two guards in `tests/test_docs_consistency.py` pin
it — the comment may name no version but the CVE boundary, and the floor may never drop below that
boundary. CLAUDE.md's change→docs map gained a row for the class. Known scope limit: the guard is
**idna-only**, so a NEW tracking comment on another dep would not be caught (no other dep carries
one today — the `ruff`/`mypy` comments state facts that survive bumps).

**Why deployed at all:** only `idna` reaches the image and it is not security-driven, so this was
initially recommended for batching — but with no further changes expected for a while there is no
next tag to batch into, and prod would otherwise sit indefinitely behind. Operator decision
2026-08-24.

Verification: 761 tests, ruff + ruff format + mypy strict clean, `uv lock --locked` ok, two
adversarial review rounds on #206 (APPROVE, APPROVE), dev auto-deploy green on this commit. Prod
param latch verified pre-tag (`dryRun=false`, `killswitchFired=false`, `enableSchedules=true`). All
three prod jobs verified live on `teetime:4462f561b771c8f1dfaaf0f856edb5b39dac9fd8` with crons +
timeouts + `dryRun=false` UNCHANGED from the v2.15.0 baseline: `teetime-job-prod-edt` `50 9 * * *` /
1200 s, `teetime-job-prod-est` `50 10 * * *` / 1200 s, `teetime-watch-job-prod` `*/10 * * * *` / 300
s; post-deploy watch cycle at 16:30 UTC ran clean (authenticated, saw both held reservations,
checked both target dates). First exercise: the Sat 2026-08-29 05:50 ET drop (books 9/5).

## infra/v2.15.0: 2026-08-16 (`main`@`8342b67`)

Blind-POST rejection **reason tagging** (#201). **NO booking-behavior change** — nothing touches
slot selection, burst size, timing, or any T0 decision path (same risk class as
`infra/v2.7.0`/`v2.12.0`). ForeUP returns HTTP 400 for two rejections carrying OPPOSITE evidential
weight, with no machine-readable discriminator — only the `msg` prose differs: `"Time not
available."` (the slot was not bookable — claimed first, OR our POST beat the release flip; the ONLY
one bearing on the pre-open-vs-race question) versus `"...1 online reservation per day."` (ForeUP
bouncing the SURPLUS POSTs of a burst we ALREADY WON). The burst collapsed both into `gone`, and the
aggregate line asserted "claimed pre-book" for every 4xx — so the 2026-08-16 drop (1 booked / 2
`daily_limit`) reported two lost races that never happened, polluting exactly the offset→outcome
signal `v2.14.0`'s stagger exists to produce, immediately before the Sat 8/22 reading.
`SlotGoneError` now carries `reason` (`unavailable` | `daily_limit` | `conflict` | `unknown`),
tagged by `ForeUpAdapter._classify_book_rejection`; `_blind_outcome_label` logs `gone[<reason>]` and
the aggregate becomes `N of M slot(s) rejected (<reason>=<count>, …)`.

**Three deliberate design points:** (1) an ALL-`daily_limit` sweep with nothing booked is NOT
reported as a race wipeout — it means a reservation for that date ALREADY EXISTED which this burst
did not make, and `_reguard_before_fallback` then short-circuits to `ALREADY_BOOKED` without the
fallback search the old text promised (it stays WARNING; a reservation the pre-T0 layer-2 guard
could not see warrants attention); (2) markers cover only wordings OBSERVED live — a 35-day prod Log
Analytics sweep found exactly TWO distinct book-rejection bodies, so the speculative "no longer
available" marker was dropped and anything unmatched surfaces as `gone[unknown]` rather than being
misfiled as race evidence; (3) `reason` is DIAGNOSTIC ONLY — every value routes identically
(`SlotGoneError` → try-next-slot), verified against every `except SlotGoneError` site.

**Evidential caution (do not lose this before Sat 8/22):** the 1-booked/2-`daily_limit` shape is NOT
established as a stagger effect. It was the first non-uniform outcome in the LOG RETENTION WINDOW,
but the pre-stagger 2026-07-11 drop produced the same shape from a SIMULTANEOUS burst (see the
`infra/v2.9.0` paragraph), so a simultaneous burst can also serialize behind ForeUP's 1/day counter.
Treat the shape as uninformative about timing until more drops land.

**Known open question (BACKLOG):** whether ForeUP's 1/day rule is scoped to the PLAY date or the
CALENDAR day the booking is made. The multi-day design implies play-date and nothing observed
contradicts it, but it is unpinned — if it were booking-day scoped, an all-`daily_limit` Sunday
burst could be caused by Saturday's reservation and the "we already hold a reservation for this
date" wording would be wrong.

Verification: 759 tests, ruff + ruff format + mypy strict clean, TWO adversarial review rounds
(APPROVE, APPROVE — round 2 caught the causal over-claim above). All three prod jobs verified live
on `teetime:8342b67f2113657b45786191b72a859df25ac4c5` with crons + timeouts + `dryRun=false`
UNCHANGED from the v2.14.0 baseline: `teetime-job-prod-edt` `50 9 * * *` / 1200 s,
`teetime-job-prod-est` `50 10 * * *` / 1200 s, `teetime-watch-job-prod` `*/10 * * * *` / 300 s.
First exercise: the Sat 2026-08-22 05:50 ET drop (books 8/29) — which is also the first real
diagnostic reading of the stagger itself.

## infra/v2.14.0: 2026-08-15 (`main`@`e6a8abb`)

The **T0 blind-POST stagger** (docs/plans/STAGGER_PLAN.md, #199). **BOOKING-BEHAVIOR CHANGE**, race
path only (`--wait` + blind-capable primary) — the first since `infra/v2.11.0`. The T0 blind burst
no longer fires all N POSTs at one instant: each sleeps to its own offset from
`scheduler.blind_post_stagger_ms` (default `(-500, -250, 0)` ms relative to T0), paired positionally
with the RANK-ordered slots, so the burst SPANS ForeUP's release boundary instead of point-sampling
it.

**Why:** every drop in the Log Analytics retention window came back 3/3 or 0/3, NEVER mixed — a
shape a genuine slot race cannot produce, since our POSTs land within ~100 ms of the open and nobody
books three specific tee times in 100 ms. A burst arriving before the release flip gets the SAME
`400 {"success":false,"msg":"Time not available."}` a claimed slot returns, and the server `Date`
header's 1-second resolution (added in `infra/v2.11.0` for exactly this question) cannot separate
them. Staggering is both a HEDGE (one POST is always SENT no earlier than T0, so a wipeout can't
take the burst as a unit) and a DIAGNOSTIC (outcomes become ordered by offset). Motivated by the
2026-08-15 miss (target Sat 8/22) and the still-unexplained 2026-07-18 miss. **Non-regression is the
binding constraint and is pinned mechanically:** `stagger[0] == -early_arrival_ms`, so the rank-0
(nearest-midpoint) slot fires at EXACTLY its pre-stagger instant and every drop already won is
unchanged — only the surplus POSTs move, and those are already 400'd by the 1/day rule when rank-0
wins. `tests/test_container_config_parity.py` asserts both `stagger[0] == -early_arrival_ms` and
`min(stagger) == -early_arrival_ms` (operator directive 2026-08-15: nothing may be scheduled EARLIER
than today's fire instant). The tail offset is `0` — SENT at 06:00:00.000, carried past the open by
network latency on ARRIVAL — chosen over `+250` to give up the least ground in a genuine race.

**Three supporting changes:** (1) the burst RE-RANKS with `rank_slots_for_request` before pairing
offsets — ranked order had been only an adapter convention the simultaneous burst never depended on,
and is now a safety property, since a worse slot POSTing first would let the 1/day rule reject the
better one; (2) a `field_validator` rejects a DESCENDING offset list (`(-500, 0, -250)` passes every
parity assertion while doing exactly that); (3) the per-POST diagnostic reports the **MEASURED**
send offset, not the planned one — on a run starting past T0 every delay is non-positive and all
POSTs go out simultaneously, so logging the planned ladder would show instants that never happened
and an operator reading a 0/N would wrongly conclude "unordered ⇒ not the boundary". Known
limitation (accepted, BACKLOG.md): offsets correlate with slot rank, so the offset→outcome signal is
confounded — a control POST (same slot at two offsets) and CAPTCHA-token recycling are deferred.

Verification: 749 tests, ruff + ruff format + mypy strict clean, TWO adversarial review rounds
(BLOCK → APPROVE), dev deploy green on this commit. All three prod jobs verified live on
`teetime:e6a8abbe72d4846099864e5d032720ad3017470a` with crons + timeouts + `dryRun=false` UNCHANGED
from the v2.13.0 baseline: `teetime-job-prod-edt` `50 9 * * *` / 1200 s, `teetime-job-prod-est` `50
10 * * *` / 1200 s, `teetime-watch-job-prod` `*/10 * * * *` / 300 s. First exercise: the Sun
2026-08-16 05:50 ET drop (books 8/23) — a non-regression check only, since both 0/3 misses (one
explained, one not) fell on SATURDAYS and every Sunday in the retention window booked cleanly. First
real diagnostic reading: the Sat 2026-08-22 drop.

## infra/v2.13.0: 2026-08-09 (`main`@`de90316`)

The dependency + toolchain refresh. **No booking-behavior change** — nothing touches slot selection,
burst size, timing, or any T0 decision path (same risk class as `infra/v2.7.0`/`v2.12.0`). Runtime
deps IN the image: `click` 8.3.3→8.4.2, `idna` 3.17→3.18 (`httpx` 0.28.1 and `pydantic` 2.13.4 were
already current). Dev toolchain — NOT in the image, `uv sync --no-dev` excludes it: `ruff`
0.15.15→0.16.2, `mypy` 2.1.0→2.3.0, `pytest` 9.0.3→9.1.1, `pytest-asyncio` 1.3.0→1.4.0, `pip-audit`
2.10.0→2.10.1. Floors in `pyproject.toml` were raised to match; they had drifted badly (`ruff>=0.5`
against a locked 0.15.15), advertising support for untested versions.

**One application-code change, behavior-preserving (#197):** `UpgradeOrchestrator. _persist_upgrade`
and `._cancel_and_book_slot` are now KEYWORD-ONLY past their leading args. `_persist_upgrade` takes
`current_booking` AND `new_result`, **both `BookingResult`** — a positional transposition
type-checked clean and would have silently persisted the OLD booking as the upgrade result. mypy
cannot catch same-typed adjacent params; the `*` can. Surfaced by ruff 0.16 promoting `PLR0917` to
stable. Verified argument-by-argument at both call sites and covered by
`test_upgrade_deletes_then_reinserts_terminal_under_lock`, which fails on a swap. `PLR0917` is
deliberately NOT ignored globally — only per-file for the three orchestrator collaborator-injection
ctors (all-distinct types, so mypy catches a swap) and `tests/**` date-builders; it stays live
everywhere else, verified non-vacuous.

**Two ruff-0.16 config consequences:** (1) `PLR0917` as above; (2) ruff 0.16 began formatting python
code blocks INSIDE Markdown, and our plan docs quote FRAGMENTS (bare ctor params) which it parses as
standalone statements and rewrites WRONGLY — turning `x: T | None = None,` into `x: T | None =
(None,)`, a TUPLE. Unnoticed, `ruff format .` would have silently corrupted 8 ratified design docs
into describing something other than what shipped. Markdown is now excluded (`extend-exclude =
["*.md"]` in `[tool.ruff]`).

**Supporting CI/config changes, no image effect:** Dependabot now manages Python via the `uv`
ecosystem (#192) with a WORKING prod/dev split — the first attempt silently collapsed because dev
deps were a `[project.optional-dependencies]` extra, which Dependabot classifies as production, so
#193 put pytest/ruff/mypy in the "python-runtime" group; #195 moved them to a PEP 735
`[dependency-groups]`, which ALSO made the Dockerfile's `uv sync --no-dev` load-bearing (it excludes
GROUPS, not extras — previously the image stayed lean only because extras are opt-in). `pip`
26.1.1→26.1.2 (#191) let the `PYSEC-2026-196` pip-audit suppression be retired (#194), so the CVE
gate runs unsuppressed. Dependabot alerts + security updates are ENABLED.

Verification: ruff clean, ruff format clean, mypy strict clean, 731 tests, pip-audit clean
unsuppressed, `uv lock --locked` passes, docker build + smoke green, dev deploy green on this
commit, three adversarial review rounds all APPROVE. Deployed while holding Sat 8/15 09:22 and Sun
8/16 09:22; first exercise is the Sat 2026-08-15 05:50 ET drop (books 8/22).

## infra/v2.12.0: 2026-08-02 (`main`@`a7a1a6c`)

The log-redaction filter + 0-match search diagnostics. **No booking-behavior change** — nothing
touches slot selection, burst size, timing, or any T0 decision path (same risk class as
`infra/v2.7.0`). Security (#187): the 2captcha API key no longer reaches stdout / Log Analytics.
httpx logs every request at INFO and the 2captcha result-poll URL carries the key as a query param —
71 such lines in the 2026-08-01 prod run. `core.redaction.RedactingLogFilter` +
`install_log_redaction()` attach to the root logger's HANDLERS (a logger-level filter does NOT see
records propagating up from `httpx`) and scrub the rendered message, `%`-args, `exc_info` tracebacks
and `stack_info`. The leaked key was **rotated** the same day (2026-08-02); both Key Vaults hold the
new value and the local `.env` was updated. Known gap (accepted): a traceback printed by Python's
default excepthook bypasses logging entirely. Observability (#188): a search that returns inventory
but matches NOTHING now logs a per-filter rejection tally + the span of tee times actually on offer,
against the requested window — which distinguishes a course-level block from a lost slot race. That
ambiguity cost real diagnosis time after the 2026-08-01 miss, whose cause turned out to be Mangrove
Bay's 8 AM shotgun Anniversary Tournament on the 8/8 TARGET date (no public tee time before ~16:07).
INFO when purely out-of-window (the routine sell-out), WARNING when any other leg fires. Also in
this tag: Dependabot action bumps (setup-python v7, setup-uv v9, checkout 7.0.1), SHA-pins verified
against upstream tags. All three prod jobs verified on the `teetime:a7a1a6c…` image with
crons/timeouts/`dryRun=false` unchanged. First exercise: the Sat 2026-08-08 05:50 ET drop (books
8/15).

## infra/v2.11.0: 2026-07-18 (`main`@`cdf5618`)

The T0-hedge restore + early-arrival diagnostic. Booking-behavior: the blind burst is reverted to
**3** (`blind_post_max_count=3`, default + all shipped configs) — burst-of-one (v2.10.0) bet the
whole drop on the single nearest-midpoint slot and lost that race with nothing else in flight (the
2026-07-18 Sat 7/25 miss, terminal `no_inventory`); the top-3 concurrent POSTs restore the slot-race
hedge, and ForeUP's 1/day rule 400-rejects the surplus once the first lands (`_cancel_extras` keeps
the best, proven live 2026-07-11 which booked the 3rd-ranked sibling). Observability:
`ForeUpAdapter.book()` logs ForeUP's server `Date` response header on every book POST — the server
clock at processing time disambiguates a **pre-open rejection** (the 500 ms `early_arrival_ms` fire
landing before the 06:00 ET open → 400 stamped 05:59:59) from a **genuine slot-race loss**
(06:00:00), which are byte-identical by body (the 2026-07-18 miss couldn't tell them apart). All
three prod jobs verified on the `teetime:cdf5618` image. First exercise: the Sun 2026-07-19 05:50 ET
drop (books 7/26) — the first burst-3 + Date-log drop.

## infra/v2.10.0: 2026-07-15 (`main`@`fb2a133`)

The email-OTP response batch (#177/#178/#179), shipped the same day MB's email-OTP gate went live.
Booking-behavior: the blind burst is **burst-of-one** (`blind_post_max_count=1`, default + all
shipped configs — ForeUP's "1 online reservation per day" rule 400-rejects surplus POSTs, so a wider
burst made the winner first-processed rather than best-ranked; a miss falls to the sequential
center-out fallback with the 2 pooled reserve tokens; **superseded 2026-07-18 by `infra/v2.11.0` —
burst reverted to 3** after burst-of-one's single-slot race loss caused the 2026-07-18 Sat 7/25
miss, see the v2.11.0 paragraph above) — and a cancel-DELETE 400 "We can't find that teetime" is
treated as already-cancelled (ForeUP uses it, not 404, for a missing/expired reservation — observed
live). OTP posture: the 2026-07-15 live recon showed the email-OTP gate is **UI-only** (the bot's
direct API book POST books unchallenged, HTTP 200 + instant confirmation), so the OtpSource stays
off the critical path; `_guard_otp_challenge` → `OtpChallengeError` (CaptchaError subclass) is the
loud observation signal if ForeUP ever extends enforcement to the API. All three prod jobs verified
on the `teetime:fb2a133` image. First drop on this image: Sat 2026-07-18 05:50 ET (books 7/25) — the
first OTP-era drop.

## infra/v2.9.0: 2026-07-10

The 2026-07-09 full-repo-scan fix batch + the python 3.14 base. Booking-behavior: a SURPLUS-cancel
failure (429/captcha/transport blip while cancelling a blind-POST extra) can no longer discard the
kept booking — `_cancel_extras` catches `Exception` broadly, and the watcher reconcile got the same
broadening with the watch-contract errors re-raised (#166). Security: the 2captcha result-poll no
longer leaks the API key into Log Analytics on a non-2xx (sanitized RuntimeError; `redact_text` also
masks credential-named URL query params) (#167); the container runs as a non-root user on a
digest-pinned `python:3.14-slim` base, all workflow actions are SHA-pinned, and Dependabot keeps the
pins fresh (#168, #174 — dev venvs already ran 3.14, the image was the lagging environment).
Observability: the blind-burst captured-`BaseException` branch now logs, the reguard-reauth-fail
WARNING + reconcile CRITICAL are test-pinned, and lock-defer logs are visible at INFO (#173).
Config/docs: `blind_post_max_count` code default aligned to **3**, the `tests/
test_docs_consistency.py` tag-agreement CI guard + the CLAUDE.md change→docs map exist (#172). The
prod jobs were rebuilt + redeployed on the `infra/v2.9.0` image (`teetime:a67eccd`, verified live on
all three jobs); its first real booking exercise (and CPython 3.14's) was the 2026-07-11 drop —
booked Sat 7/18 09:30 (3rd-ranked; the two blind-burst siblings were 400-rejected by the
1-reservation/day rule, the observation that motivated v2.10.0's burst-of-one).

## infra/v2.8.0: 2026-06-29 (`main`@`21b24cf`)

The blind-POST fallback rework + scan hardening (a booking-behaviour change): the booking jobs run
`blind_post_max_count=3` + `blind_post_fallback_token_reserve=2`, the concurrent hedge search is
dropped, and the 0-booked path fires a FRESH search strictly after the re-guard
([RESEARCH_FALLBACK_PLAN.md](./plans/RESEARCH_FALLBACK_PLAN.md), PRs #157–#160), plus the
robustness fixes #161–#164 (book() 429 → `RateLimitError`, re-guard skip-on-reauth-fail, a
blind-burst `BaseException` secures a booked sibling).

## infra/v2.7.0: 2026-06-23 (`main`@`b2c0051`)

Observability + redaction hardening, no booking-behaviour change: the booking job's `_run` logs a
traceback before exit on a failed run (#154), and `redact_text` Luhn-masks PANs in free-text logs
(#153).

## infra/v2.6.0: 2026-06-23

Infra-only shared-ACR consolidation: the ACR moved to a dedicated `rg-teetime-shared` with both envs
as non-owners (AZURE_PLAN §2.1/§10.6).

## infra/v2.5.0: 2026-06-22 (`main`@`ddf0112`)

The runtime feature set, `dryRun=false`: the **blind-POST race feature**
([BLIND_POST_PLAN.md](./plans/BLIND_POST_PLAN.md), PRs #125–#130: Mangrove-Bay-only concurrent
blind book POSTs at T0 for the top-N synthesized in-window slots, keep-best + cancel-extras in-run,
re-guard before the search fallback, watcher >1-reservation reconcile crash-net) and the #131
soft-login-skip fix (record the post-T0 re-auth skip only on a session-established login). Also
active from earlier tags: multi-day Sat+Sun booking, the 4 PM-day-before booking cutoff, the
Portal-editable skip-days (`TEETIME-SKIP-DATES` Key Vault secret, present in both vaults), the
watcher today+7 horizon (#119) and CAPTCHA `TimeoutError` recovery (`book()` / `prepare_book()` →
`CaptchaError`, lead 120 s; #120).

## infra/v2.4.0

The **race pre-warm bundle** ([RACE_PREWARM_PLAN.md](./plans/RACE_PREWARM_PLAN.md)): pre-T0
ForeUP login pre-warm + layer-2 guard, a multi-token concurrent CAPTCHA pool, and the race-path
leading-search-sleep trim.

## infra/v2.2.0

Within-window upgrade: a strictly-closer-to-midpoint slot in the same tier triggers
cancel-before-book.

## infra/v2.1.0: 2026-06-10

Multi-day re-architecture live ([MULTIDAY_PLAN.md](./plans/MULTIDAY_PLAN.md),
[PERDAY_WINDOWS_PLAN.md](./plans/PERDAY_WINDOWS_PLAN.md),
[LEADTIME_SKIP_PLAN.md](./plans/LEADTIME_SKIP_PLAN.md)): daily booking crons + booking-day gate,
Saturday and Sunday booked (one reservation per day), per-day windows, the booking cutoff and
skip-days. The renamed `-edt`/`-est` jobs are deployed in both envs and the old
`-edt-sun`/`-est-sun` orphans were deleted per the AZURE_PLAN §10.2 runbook.

## Before v2.1.0

M6 took prod live (`dryRun=false`; [M6_PLAN.md](./plans/M6_PLAN.md)). A real booking race ran
2026-06-07 and lost on CAPTCHA latency, which led to the race-path CAPTCHA pre-fetch (#68) and the
book-POST 4xx → next-slot fallback (#67).
