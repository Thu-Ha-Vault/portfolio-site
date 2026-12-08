# thuha.ceovanta.com

Personal site: **projects** + a **knowledge blog** generated from my Obsidian vault (`Sky_Vault`).
Built with [Astro](https://astro.build), hosted on Vercel, bilingual UI (Tiếng Việt / English).

## How content gets here

`scripts/sync-vault.mjs` reads the vault (default `../Sky_Vault`, override with `VAULT_DIR`) and writes:

| Vault | Site | Notes |
| --- | --- | --- |
| notes under `Resources/**` (minus `blog.exclude`) | `/blog/<post>/` | flat, short URLs from the note title (`Course 6:`, `01 -`… prefixes removed) |
| each folder's `_MOC - X.md` under `Resources/` | `/topics/<topic>/` | top-level folders use English slugs from `blog.topicSlugs` |
| folders listed in `projects` | `/projects/<slug>/`, `/projects/<slug>/<note>/` | project slug, showcase title and vi/en summary set in `site.config.json` |
| embedded images (`![[x.png]]`) | `public/vault-assets/` | JPG/PNG are auto-rotated and converted to WebP (q78, long edge ≤ 1600px) with `sharp`; SVG/GIF/WebP are copied as they are. Sizes go to `src/data/images.json`, which `src/lib/rehype-images.mjs` uses for `width`/`height` |

Conversions: `[[wikilink|alias]]` → site link (or plain text when the target isn't published), callouts → boxes,
`==highlight==`, LaTeX (KaTeX), mermaid, Dataview/Tasks query blocks removed, `%%comments%%` removed,
email addresses replaced with `[email hidden]` (allow-list them in `allowEmails`).

Covers: each note gets its first suitable JPG (aspect 0.6–1.8, not a screenshot, handwritten page or
anything in `images.exclude` / `images.coverSkip` / `images.coverSkipFolders`) as its cover. Set `cover: none`
in the note's frontmatter to turn that off, or `cover: <file>` (or `[[file]]` or a URL) to choose it; `cover_alt`
sets its alt text. Notes without a photo get a procedural "vesicle + molecule" cover, generated at build time by
`src/lib/cover.ts` (`/covers/…svg`, `/covers/thumb/…svg`, `/og/…png`), so nothing per-post is committed.

To keep a note off the site, add `publish: false` to its frontmatter. Notes that are still empty skeletons
(headings only, under 200 characters of text) are skipped automatically until they have content.

Also generated: `/rss.xml`, `/sitemap-index.xml`, Open Graph tags, JSON-LD (Person, BlogPosting),
share buttons (Facebook, LinkedIn, X, Threads, copy link) and a CEOVANTA call-to-action with UTM tags
(`utm_source=portfolio&utm_medium=referral&utm_campaign=<home|post_<topic>|project_<slug>|footer>`) so visits
from this site show up separately in ceovanta.com analytics.

## Articles and their English versions

The blog publishes finished articles from `Projects/Portfolio Website/Bài viết/<topic>/BV - <name>.md`
(`type: article`, `replaces: "<source note path under Resources/>"`). Each one takes the URL of its source note,
`/blog/<slug>/` (`articles` in `site.config.json`). An article can also have an English version:

- **Vault:** a file next to the Vietnamese one, `BV - <name> (EN).md`, with `type: article`, `lang: en`, the same
  `replaces:` value, `translation_of: "[[BV - <name>]]"`, an English `title` and `description` (at most 155
  characters), and the usual `status`, `date`, `word_count`, `parent`, `tags`. The Vietnamese article has no `lang`
  key. The body follows the same rules as any article (`**Links:**` line, wikilinks, `![[image.png]]` embeds).
- **Site:** `/en/blog/<slug>/`, at the slug of the Vietnamese page, always with the English UI and
  `<html lang="en">`. `/en/blog/` lists the English articles and `/en/rss.xml` is their feed. The sync writes them to
  `src/content/blog-en/` (same inner paths as `src/content/blog/`); both entries of a pair carry `translationUrl` and
  `translationTitle`. No page under `/en/` is built while the vault has no English article (the feed is empty).
- **Pairing:** by `replaces`, not by file name. The English version is published only while its Vietnamese article
  is; `publish: false` on the English file hides the English page alone.
- **Links:** inside an English article a wikilink leads to the English page of its target when there is one and to
  the Vietnamese page otherwise. `[[BV - <name> (EN)]]` leads to the English page from any note.
- **Pages:** both versions have `hreflang` links (`vi`, `en`, `x-default` → Vietnamese), their own canonical URL,
  `inLanguage` in the JSON-LD and a link to the other version in the byline ("Read in English" / "Đọc bản tiếng
  Việt"). The blog index, the home list and the topic pages show the English title and link to the English page
  while the UI is in English (`data-en` / `data-href-en`, swapped by the language toggle in `Base.astro`).
  The sitemap lists both versions as each other's alternates.

## Design

"Thin film" (full spec: `docs/redesign-spec.md`). The whole site sits in the galaxy's violet space: iridescent
lipid vesicles and white ball-and-stick polyhedra (one shape per topic). Noto Serif Display for display type
(the condensed width axis gives the project pages their poster voice) and Be Vietnam Pro for UI and reading;
both cover Vietnamese. Topic colours, polyhedra and the iris gradient live in one place, `src/data/topics.ts`.
Dark is the default; reading pages (posts, topics, project notes) offer an opt-in "Đọc nền sáng / Light reading"
mode, stored in `localStorage.reading`.

The home hero is an interactive 3D galaxy (Three.js, loaded only when it scrolls into view): each topic is a neon
spiral arm, each note a star, courses form constellations (lines to their course star) and wikilinks between notes
are faint light trails. Drag sideways to rotate, +/- to zoom, click a star to open the note; the pause button stops
all motion and `prefers-reduced-motion` is respected live. Data: `public/data/galaxy.json`, written by the sync.
Project pages use "neon brutal" accents (thick borders, iris shadow slabs); reading, search, tables and errors stay
minimal and still. Projects show an Ask → Act progress track read from the task list in the project's MOC.

Search links: `/blog/?q=<query>&topic=<id>` prefills the search box and the topic filter (the 404 page uses it).

## Everyday use

```bash
npm install          # first time only
npm run sync         # pull latest notes from the vault
npm run dev          # http://localhost:4321
npm run publish      # sync + commit + push → Vercel deploys automatically
```

## Settings

`site.config.json`: your name, bio (vi/en), social links (GitHub, Kaggle, LinkedIn, Tableau, email; the footer
shows an icon only for links that are filled in), which project folders to show, and per-project links
(GitHub repo, Kaggle notebook, Tableau dashboard). Also:

- `images`: `maxEdge` and `quality` for the WebP conversion; `exclude` (globs never used as a cover or in the
  gallery, for privacy), `coverSkip` and `coverSkipFolders` (never auto-picked as a cover).
- `gallery`: the owner-approved photos for the home strip "Từ phòng lab và thực địa" (`file`, `note`, `alt`,
  optional `alt_en`, `sci` and `crop`). The sync writes 480/960px true-colour and fluorescence-LUT WebPs to
  `public/vault-thumbs/` and the list to `src/data/gallery.json`; the strip shows only with 3 or more photos.
- `projects[].cover`: `{ src, alt, alt_en? }` for a real project cover under `public/`. Leave `src` empty to keep
  the procedural banner (captioned "Minh hoạ / Illustration").
  `public/project-covers/virtual-lab.webp` is a one-off headless-Chrome capture of
  `Virtual_Lab/figures/thermocycler/thermocycler.html` with `--anatomy-page` and `--anatomy-card` set to
  `#1a0b45` and the plate chrome hidden, cropped 16:9 to 1600×900.
- `projects[].page`: one note inside the project folder that is the whole project page (instead of the folder's
  MOC). The folder's other notes are not published, and wikilinks to them lead to the project page. Virtual Lab
  uses it (`00 - Giới thiệu Virtual Lab.md`); its old note URLs redirect to `/projects/virtual-lab/` (`redirects`
  in `astro.config.mjs`).
- `projects[].links.app` + `appName`: a live app hosted on this site; shown first in the project head as a filled
  "Mở <appName> / Open <appName>" button.

## Virtual Lab app (`public/virtual-lab/`)

The browser build of the private repo `Virtual_Lab`, served at `/virtual-lab/` (Astro copies `public/` untouched).
It is the output of that repo's `tools/build-site.sh` (index.html, sw.js, src/, data/, vendor/ with Three.js r170,
CC0 assets/, built figures `figures/*/*.html` and `model.mjs`), minus `_headers`; no tests, desktop app, `.claude/`
or CLAUDE.md. All paths are relative, so it runs under any sub-path. To update it:

```bash
cd ~/Desktop/Sky/Virtual_Lab && git pull && bash tools/build-site.sh /tmp/vl-site
rm -rf ~/Desktop/Sky/portfolio-site/public/virtual-lab && cp -R /tmp/vl-site ~/Desktop/Sky/portfolio-site/public/virtual-lab
rm ~/Desktop/Sky/portfolio-site/public/virtual-lab/_headers
```

## Performance
Mobile PageSpeed on the home page went from 43 to the mid-90s (Lighthouse, Nov 2026). Keep these when changing the site:
- **Fonts are self-hosted** in `public/fonts`: static faces subset to Latin + Vietnamese, about 20 KB each, built by `scripts/build-fonts.sh`. Do not add Google Fonts links back. A new weight or style needs a new face there and an `@font-face` in `src/styles/global.css`.
- **The 3D galaxy starts on the first interaction** (pointer, touch, wheel, key or scroll). Until then the CSS poster shows. Loading three.js at page load costs phones several seconds of main-thread time.
- **The header blur is desktop only**. Phones and tablets get a tinted solid bar.
- **Mermaid loads when a diagram comes near the viewport**.

## IndexNow (Bing and other IndexNow engines)

- Key file: `public/1450cd14c30544bf7bd823fe4aec697e.txt` → `https://thuha.ceovanta.com/1450cd14c30544bf7bd823fe4aec697e.txt` (the key is public by design).
- After every push that adds or changes pages, once the deploy is live (GitHub Actions green, about 2 minutes):

```bash
bash scripts/build-locked.sh build      # dist/ must match what was pushed
python3 scripts/indexnow.py             # sends only new/changed URLs (VI + EN) from dist/sitemap-*.xml
python3 scripts/indexnow.py --dry-run   # preview
```

- The script checks the live key file first, posts batches of at most 10,000 URLs to `https://api.indexnow.org/indexnow`
  and records accepted URLs (with a hash of the built page) in `scripts/.indexnow-sent.json`. 200/202 = accepted;
  on 400/403/422/429 it stops and records nothing. Google does not use IndexNow (Search Console sitemap only).

## Deploy (GitHub Pages)

- Repo `Thu-Ha-Vault/portfolio-site` (organization; pushed with `scripts/push.sh` as lucynguyen777); every push to `main` runs `.github/workflows/deploy.yml` (npm ci → astro build → GitHub Pages).
- Custom domain `thuha.ceovanta.com` (`public/CNAME`), DNS: `CNAME thuha → thu-ha-vault.github.io` at Hostinger.
- Content is synced locally from the vault (`npm run sync`) and committed; CI only builds.
- First-time setup: run `scripts/publish-github.sh` once.
