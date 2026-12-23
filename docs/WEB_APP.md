# The web app

Back to the [README](../README.md). Settings: [CONFIGURATION.md](./CONFIGURATION.md#web-settings).

<!-- toc -->
## Contents

- [Pages](#pages)
- [The ranked form](#the-ranked-form)
- [How the site behaves](#how-the-site-behaves)

<!-- /toc -->

The invite-only site from [MULTIUSER_PLAN.md](../MULTIUSER_PLAN.md). It is **deployed to prod**
(`teetime-web-prod`, MU-18) and to dev (`teetime-web-dev`, dry-run, MU-17). Users bring their own
ForeUP login (stored AES-GCM-encrypted), pick ranked (course, time window) options, and the tenant
jobs book for every account at the drop.

```bash
uv run teetime web --host 127.0.0.1 --port 8000
```

## Pages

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

## The ranked form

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

## How the site behaves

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
- **A posted link shows a preview card.** X, iMessage and Slack ask for `/`, are redirected to the
  sign-in page and read its `og:` / `twitter:` tags; X draws no card at all without an image
  (2026-12-23). The image is `web/static/og-image.png` (1200x630), rendered from
  `docs/og-image/index.html` with the headless-Chrome command in that file's header; re-render and
  commit it after a branding change. Its URL and `og:url` are absolute on `TEETIME_PUBLIC_BASE_URL`.
  The card and its tags say only what the sign-in page already shows a stranger: the name and
  "invite-only" (no tagline, no course name or logo, no emoji glyph). Signed-in pages carry no
  card tags. Pinned by
  `tests/web/test_web_social_card.py`.
- **Sign-in is Google OAuth** in every deployed env, and only an email the operator invited can
  sign in. A person on a non-Gmail address (comcast.net, say) creates a Google account on that
  address first; the sign-in page says how. GitHub sign-in is supported in code but unwired in
  infra.
- Without `TENANT_CREDS_KEYRING`, connect/refresh/cancel answer "not available".
