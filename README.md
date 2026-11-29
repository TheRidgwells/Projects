<p align="center">
  <img src="https://global.media.ridgwell.family/logo.png" width="300" alt="The Ridgwell Family">
</p>

# The Ridgwell Family Projects

### *The Ridgwell Family's sites and projects, all in one place: [projects.ridgwell.family](https://projects.ridgwell.family)*

[The Ridgwell Family Projects](https://projects.ridgwell.family) is a small, static, no-build-step website that links out to the family's other sites: personal pages, the family cats' page, Ridgwell Social, the archives, and Ridgwell Status, the status page that keeps an eye on them all.

- Plain HTML, CSS, and JavaScript: no framework, no bundler, no dependencies to install
- Deployed to [GitHub Pages](https://pages.github.com/) via `.github/workflows/pages.yml`
- No accounts, no ads, no tracking scripts, no cookies
- **The cat:** StuxieDev's kat follows your pointer on every page (`<script src="https://kat.stuxie.dev/kat.js?v=…" data-kat="olly" data-name="cat" defer>` in each page's `<head>`), as Olly; the footer's **Your cat** menu (`data-kat-picker`) swaps him for Lily, Poppy, Dougal or the bi cat, or none, kept in `localStorage` as `sdKat`.
- Fonts and scripts served from the site itself; the only off-site requests are the family logo and icon from `global.media.ridgwell.family`, the seasonal overlay script, the cat from `kat.stuxie.dev`, and the hero eyebrow's live status from Ridgwell Status's `summary.json` on GitHub
- The hero eyebrow is a live status badge: it reads "All operational" (or Degraded, Partial outage, Major outage) in the matching colour, links to status.ridgwell.family, and stays a plain eyebrow if the status can't load
- Dark and light themes, following your system preference, with a toggle in the header

---

## Projects listed here

| Project | What it is | Site | Repo |
|---|---|---|---|
| The Ridgwell Family | The Ridgwell Family's home page (under maintenance at the moment) | [the.ridgwell.family](https://the.ridgwell.family) | — |
| Leo JD Ridgwell | Leo's personal site: a blog about his work, life and projects, with his experience, portfolio and CV | [leo.ridgwell.family](https://leo.ridgwell.family) | — |
| Elisia | Elisia's site, still being built (a coming-soon page for now) | [elisia.ridgwell.family](https://elisia.ridgwell.family) | — |
| The Ridgwell Archives | The family's retired websites and projects, archived | [archives.ridgwell.network](https://archives.ridgwell.network) | — (private) |
| Lily, Poppy, Olly & Dougal | The Ridgwell cats, being cats: an animated page where the family's cats wander about, with Lily and Dougal remembered there too | [cats.ridgwell.family](https://cats.ridgwell.family) | — (private) |
| Ridgwell Social | The family's own Fediverse server (GoToSocial, with a Ridgwell blue theme) | [social.ridgwell.family](https://social.ridgwell.family) | — (private) |
| Ridgwell Status | Live status of the family's websites | [status.ridgwell.family](https://status.ridgwell.family) | [TheRidgwells/Status](https://github.com/TheRidgwells/Status) |
| The Ridgwell Family Projects | This site: every family site and project, in one place | [projects.ridgwell.family](https://projects.ridgwell.family) | [TheRidgwells/Projects](https://github.com/TheRidgwells/Projects) |
| Leo JD Ridgwell v1 (discontinued) | The original WordPress leo.ridgwell.family (2020–2026), replaced by the rebuild and kept as it was | [v1-leo.ridgwell.family](https://v1-leo.ridgwell.family) | — |

This table (and the matching cards on the site) is the source of truth for what's listed: update both together when a site is added, retired, or renamed. Only public sites are listed; nothing from the family's private homelab.

## Local development

```
./dev-server.sh          # http://127.0.0.1:8080, DEV_MODE forced on
./dev-server.sh 3000 --no-dev-mode
./dev-server.sh --lan    # also open it from a phone or another device on the home network
```

Add `--lan` to open it from a phone or another device on the home network: it listens on every interface instead of only 127.0.0.1, and prints the addresses to open (`http://<address>:<port>`; usually the 192.168.x.x one). Allow Node through the firewall if Windows asks.

A local copy is never indexed: the dev server sends `noindex, nofollow` on every response and page, and its robots.txt names no sitemap (the live site's does).

On Windows, use `dev-server.bat` instead. No `npm install` needed: the dev server is a single dependency-free Node script (`dev-server.js`); Node just needs to be installed. See [CONTRIBUTING.md](CONTRIBUTING.md) for more.

## Tests

```
bash tests/version.sh     # VERSION.md, CHANGELOG.md and the commit script's version rules
node tests/site.test.js   # every page's head (the five icon tags), footer, embeds and off-site requests; the icon files;
                          # the sitemap and robots.txt; noindex on a local copy (it starts dev-server.js); changelog renderer
```

Both also run in CI (`.github/workflows/ci.yml`).

## Versioning

This project is **stable** and uses [Date Versioning](https://datevers.ing): each release is its UTC release date as `YY.MM.DD` (tag `vYY.MM.DD`), with `-1`, `-2`… for later releases the same day. v26.11.07 was its first stable release; before it, v0.1.0 to v0.6.0 were pre-stable, on [Semantic Versioning](https://semver.org) `0.x.y`, and it never goes back. See [CHANGELOG.md](CHANGELOG.md) for what changed in each release.

## License

&copy; 2026 The Ridgwell Family. All rights reserved. Made by Leo JD Ridgwell. This repository is not licensed for reuse or redistribution. The fonts in `assets/fonts/` (Lato and Poppins) are under the SIL Open Font License.
