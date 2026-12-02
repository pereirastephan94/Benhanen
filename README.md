# Caleb Pereira — portfolio

Static site, served by GitHub Pages from the `main` branch at `/Benhanen/`. All asset paths are relative.

- `index.html` — the whole page (styles and script inline). The script at the bottom holds two data arrays:
  - `W` — clients with work to show. Each entry has an anchor `id`, client, sector, format, year, agency, role, status and its images, films or LinkedIn links. The first entry opens on load.
  - `M` — clients with nothing to show yet, listed as text under "Also written for". Give one an image and move it into `W`.
- `img/` — screenshots and ad creatives (WebP), plus `og-card.jpg`, the 1200×630 image used in link previews.
- `media/` — films (MP4) and their poster stills (JPG).

Every client row has an address, e.g. `…/Benhanen/#cbre`, which opens that row. Useful in a cover note.

## Still to add

Nothing on the page is a placeholder any more, but these are missing. Each has an HTML comment in `index.html` marking where it goes.

- **LinkedIn URL.** No link is shown until we have it. Goes in the Contact row.
- **Résumé PDF.** Add the file to the repo, then uncomment the link in the hero (next to the email button) and in the Contact row.
- **Portrait.** The About section is text only. Add `img/portrait.webp` above the facts list.
- **Images for the "Also written for" clients** (IIFL Gold Loans, SWITCH Mobility, FanCode, Sleeping Giant, Chevron, Amazon Business, cult.fit, ZKTeco USA, Bayy Perfumes, VitalProbe, AVI Global Plast, Excel Security Systems, Likhde India, Go Solo Stays).
- **Missing years** for Greaves Electric Mobility, Contraband and Stealth-Masters.

## If the address changes

Link previews need absolute URLs. `og:url` and `og:image` in the `<head>` point at `https://pereirastephan94.github.io/Benhanen/`; change both if the site moves to another address or a custom domain.

The link-preview card was made from the page's own type. To change its wording, rebuild a 1200×630 image and replace `img/og-card.jpg`.
