# Changelog

All notable changes to The Ridgwell Family Projects (projects.ridgwell.family) are documented here. The format is
based on [Keep a Changelog](https://keepachangelog.com/en/1.1.0/), with sections in a fixed order: Added, Changed,
Fixed, Removed, Security, Deprecated. It uses [Date Versioning](https://datevers.ing) (`YY.MM.DD`, the UTC release date, with `-1`, `-2`… for
later releases the same day) since v26.11.07, its first stable release; v0.1.0 to v0.6.0 were pre-stable, on
[Semantic Versioning](https://semver.org) `0.x.y`.

## v26.11.29

### Added
- **The full icon set.** Phones, home screens and bookmarks now show the Ridgwell Projects icon:
  - a 32 px PNG, alongside `favicon.ico` (16, 32 and 48 px);
  - a solid 180 px `apple-touch-icon.png`;
  - 192 px and maskable 512 px PNGs.

  `scripts/make-icons.py` (Pillow) rebuilds them from `assets/img/icon-512.png` when it changes. Every page's `<head>` has the five icon tags (favicon, 32, 192, apple-touch-icon, manifest), each with `?v=<version>` so a new icon shows after a release. `scripts/icon-tags.py` writes them, and `commit.sh`/`commit.bat` run it before every release commit.

### Changed
- **The web manifest opens the site as `standalone`** from a home screen (it was `browser`).
- **Local copies are never indexed.** `dev-server.js` sends `noindex, nofollow` on every response and in every page, and serves a robots.txt that lets crawlers in but names no sitemap. The live site is unchanged: its robots.txt names `sitemap.xml`, and nothing on it says noindex.
- **`tests/site.test.js` checks more:**
  - each page's five icon tags carry this release's version;
  - the icon files are there;
  - robots.txt names the sitemap and has no Disallow;
  - `sitemap.xml` and `/sitemap/` list the same pages;
  - a local copy sends noindex, which it checks by starting the dev server.

### Fixed
- **The apple-touch icon is linked with its size, and the 192 px icon is linked from every page**, so iOS and Android pick the right ones.

## v26.11.22-1

### Fixed
- **The changelog's v26.11.21 heading is back**: adding v26.11.22 above it had removed it, so Ridgwell Social's entry read as part of v26.11.22.

## v26.11.22

### Added
- **A Discontinued section, with Leo JD Ridgwell v1** (Leo): the original WordPress leo.ridgwell.family (v1-leo.ridgwell.family, 2020–2026), replaced by the rebuild. It uses the dimmed, dashed "Discontinued" card the stylesheet already had, as on StuxieDev Projects.

## v26.11.21

### Changed
- **Ridgwell Social is live** (social.ridgwell.family): its card loses the "In development" badge, and its description says it has the Ridgwell blue theme (it was going to be the cats' page's cream and terracotta) and a front page listing the family's accounts.

## v26.11.15-1

### Changed
- **Branches: `test` → `staging` → `main`.** Releases are still made on `test`, and now go live through two pull requests: `test` into `staging`, then `staging` into `main`. Nothing is pushed to `staging` or `main` directly. `commit.sh` / `commit.bat` refuse to run on `staging` or `main`, and print the push (`git push origin test --tags`) and both `gh pr create` commands. CONTRIBUTING.md describes it in "Branches and going live". There's no staging copy: nothing deploys from `staging`. CI runs on `staging` and on pull requests into it too.

## v26.11.15

### Added
- **`--lan` for the dev server** (`dev-server.sh`/`.bat`/`dev-server.js`): it listens on every interface instead of only 127.0.0.1, so a phone or another device on the home network can open the site, and prints the addresses to open (usually the 192.168.x.x one).

## v26.11.08-1

### Fixed

- **The cat gets kat.stuxie.dev's newest script,** so it says "Pat the cat" and remembers a bi cat pick from page to
  page. The script's address now ends `?v=26.11.08`: the old `?v=` had been cached with the script from before those
  fixes.

## v26.11.08

### Added

- **The cat.** StuxieDev's kat from [kat.stuxie.dev](https://kat.stuxie.dev) follows your pointer on every page, as
  Olly, called a cat, like on leo.ridgwell.family. The footer's new **Your cat** menu swaps him for Lily, Poppy,
  Dougal or the bi cat, or turns him off; the choice is kept in your browser as `sdKat`. The privacy and cookies pages
  list it, and the site test allows its script.

## v26.11.07-2

### Changed

- **Leo JD Ridgwell is live.** leo.ridgwell.family has launched (its first stable release), so its card loses the
  "Coming soon" badge and its description no longer says it's coming soon.

## v26.11.07-1

### Fixed

- **The version test passes now the site is stable.** `tests/version.sh` still expected the commit script to accept
  a `0.x.y` version, which it rightly refuses once there's a Date Version tag, so CI failed wherever the tags were
  fetched. It now checks that `VERSION.md` is a Date Version; the switch itself (accepted before a Date Version tag,
  refused after) is still tested in a scratch repository.

## v26.11.07

### Changed

- **The first stable release.** The site moves from pre-stable [Semantic Versioning](https://semver.org) (`0.x.y`)
  to [Date Versioning](https://datevers.ing): from now on each release is its UTC release date as `YY.MM.DD`, with
  `-1`, `-2`… for later releases the same day. There is no 1.0.0; this is v26.11.07, and it never goes back to `0.x.y`
  (the commit scripts refuse). Nothing on the site changes but its version.

## v0.6.0

### Added

- **The hero eyebrow is a live status badge.** Once Ridgwell Status loads, it reads only the status, "All operational",
  "Degraded", "Partial outage" or "Major outage", in a status badge's colour with a dot that pulses when all is up
  (not with reduced motion), and links to status.ridgwell.family. It keeps the eyebrow's size and shape, and stays the
  plain "The Ridgwell Family" eyebrow if the status can't load. `assets/js/status-eyebrow.js`, tested in
  `tests/site.test.js`.

### Changed

- **One live request:** the eyebrow's status, from Ridgwell Status's `summary.json` on GitHub, is the site's only live
  off-site request. The Privacy and Cookies pages, CONTRIBUTING and the README say so.

## v0.5.3

### Fixed

- The README's project table lists The Ridgwell Family Projects itself, as the site's cards do, and its intro names
  Ridgwell Social, the archives and Ridgwell Status.
- `CONTRIBUTING.md` lists the `development` card state (Ridgwell Social's), no longer waits for status.ridgwell.family
  to go live (it is), and points to `scripts/badge-icons.py` for new project icons.

## v0.5.2

### Changed

- The Status card is now called **Ridgwell Status**, like Ridgwell Social (and in the README's table).

## v0.5.1

### Changed

- `scripts/badge-icons.py` takes `--size=512`, for Ridgwell Social's instance avatar.

### Fixed

- **The Ridgwell Family** card says **Coming soon**, not Maintenance: the.ridgwell.family is a coming-soon page
  while it's rebuilt, and already answers for everyone's @ridgwell.family Fediverse handle.
- **Leo JD Ridgwell**'s card describes the rebuilt site (PHP: experience, portfolio, reports and CV), marked
  **Coming soon**, with a link to the original WordPress site at v1-leo.ridgwell.family.

## v0.5.0

### Added

- **New project icons** for Ridgwell Social, Status and this site, in the badge style projects.stuxie.dev uses: the
  family emblem on a round navy avatar in a Ridgwell blue ring, with a badge in the corner. Ridgwell Social's badge
  is the Fediverse mark, Status's a heartbeat line, and Projects' a `<•>`. `scripts/badge-icons.py` (Pillow) makes
  them.
- **The Ridgwell Family Projects** (this site) has its own card. The hero counts 8 sites.

### Changed

- The Discord embed lists Ridgwell Social and this site, and counts 8 sites.

### Removed

- The old Status icon (`status.svg`), replaced by the new one.

## v0.4.0

### Added

- **Ridgwell Social** (social.ridgwell.family): the family's own Fediverse server, GoToSocial with a Ridgwell Family
  theme, with an **In development** badge until it's live. Its repository is private, so the card links the website
  only. The hero counts 7 sites.
- **An In development badge** (`data-state="development"`), with a code-brackets glyph, as on projects.stuxie.dev.

## v0.3.0

### Added

- **The Ridgwell Archives** (archives.ridgwell.network): the family's retired websites and projects, with the Ridgwell
  Archives' own icon (the family logo on its navy square, as the LJDR Archives has). The hero counts 6 sites.

### Fixed

- The Status card no longer carries the "coming soon" state: status.ridgwell.family is live.

## v0.2.3

### Changed

- **The footer is one row, as on services.stux.group**: the copyright on the left, the links in the middle, and the
  family logo with "Created with… by Leo JD Ridgwell" on the right (it was a second, centred row).

## v0.2.2

### Added

- **A Status link in every footer**, to status.ridgwell.family, as on services.stux.group.

### Removed

- The "A Ridgwell Family Project" line beside the footer logo: the logo and the "Created with…" credit stay, as on
  services.stux.group.

## v0.2.1

### Changed

- **Get in touch** points to Leo: the email is leo@ridgwell.family and the site button is leo.ridgwell.family.

## v0.2.0

### Added

- **The seasonal overlays**, as on projects.stuxie.dev: a "Today's overlay" button in the header area (for example
  "👻 Spooky season" at Halloween) plays the season's overlay from
  [SeasonalOverlaysLibrary](https://seasonaloverlayslibrary.stuxapis.net) by StuxAPIs, with a credit line under it.
  The Privacy and Cookies pages say it loads from `seasonaloverlayslibrary.stuxapis.net`, and the tests allow that one
  script.

## v0.1.0

### Added

- **The Ridgwell Family Projects**, a static index of the family's public sites and projects for
  projects.ridgwell.family, modelled on StuxieDev Projects and in the family's colours (blue `#2a6bff` on a deep navy
  `#061033`), in dark and light themes with a toggle in the header
- Cards for **The Ridgwell Family** (the.ridgwell.family, marked Maintenance), **Leo JD Ridgwell**
  (leo.ridgwell.family), **Elisia** (elisia.ridgwell.family, Coming soon), **Lily, Poppy, Olly & Dougal**
  (cats.ridgwell.family) and **Status** (status.ridgwell.family, Coming soon)
- The **Boring Legal Stuff** hub at `/legal/`, with the Privacy Policy, Terms and Ethics, Cookies Policy, Imprint,
  Disclaimer and Opt-Out Preferences pages
- The footer: the copyright line, the version number (linking to the changelog), "A Ridgwell Family Project" with the
  family logo, and "Created with love / code / coffee by Leo JD Ridgwell", all in normal case
- A changelog page at `/changelogs/` that renders this file, with its sections always in the fixed order and colours
- A sitemap (`/sitemap/`, `sitemap.xml`), a 404 page, and a favicon set made from the family icon
- Self-hosted fonts (Lato and Poppins): the only off-site requests are the family logo and icon from
  `global.media.ridgwell.family`
- `dev-server.sh` / `dev-server.bat`, with dev mode on by default and `--no-dev-mode` to turn it off
- `commit.sh` / `commit.bat`, which read `VERSION.md`, accept a `0.x.y` or a real, non-future Date Version, refuse
  anything else (including `1.0.0`) and going back to `0.x.y` once a Date Version tag exists, then commit and tag
- `tests/version.sh` and `tests/site.test.js`, run in CI, and the GitHub Pages and release workflows
