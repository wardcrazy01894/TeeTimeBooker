# Roadmap

Back to the [README](../README.md).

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

Engine milestones in detail: [PLAN.md §16](../PLAN.md) and §20. Multi-user milestones:
[MULTIUSER_PLAN.md §12](../MULTIUSER_PLAN.md). Future wants: [BACKLOG.md](../BACKLOG.md).

## What is live, and what was cut

- **Adapters.** ForeUP: live bookings at Mangrove Bay since M6. TeeItUp: live booking and cancel
  confirmed against Sydney Marovitz (2026-05-29).
- **Live in prod.** Per-person dates and weekly bookings with ranked (course, time window)
  options, one reservation per day, a booking cutoff each person can set (default 16:00 the day
  before), skips per person on the site, the cancellation watcher with auto-upgrade, and the 06:00
  race path (login pre-warm, pre-solved CAPTCHAs, a staggered blind-POST burst).
- **Cut on purpose.** M2.T3 in-run reconciliation (the watcher reconciles an uncertain booking on
  its next poll), and M3 SQLite and M4 email for the single-user path (the live
  `list_reservations()` check is the double-booking guard; the course emails confirmations).
