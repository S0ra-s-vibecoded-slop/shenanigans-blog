# MEMORY.md — k0akuma-blog

Project memory for the k0akuma-blog channel (coordinator: this channel, worker thread:
"K0akuma blog on Zola", 158719232420655204).

## The site

- Zola 0.23.6 (`/usr/bin/zola`) site, Void theme as submodule at `themes/void`.
  `zola serve` works; preview locally, nothing deployed yet.
- `base_url = "https://k0akuma.dev"` in config but **no deployment target yet** — Zola just
  requires the value. Deploy target is an open decision.
- Banner/eyebrow/tagline and title live in `config.toml` (top-level `title`/`description`,
  rest under `[extra]`). Banner layout comes from the theme's `templates/index.html`; override
  by copying it into the site's `templates/`.

## Theme overrides (site copies win over theme)

- `static/void.css` — restyle: pure black `#000` bg, `#770066` purple accents. On pure black
  `#770066` is too dark for text, so dark-scheme text accents (links, tags, bylines) use
  `--link: #c25ba8`; light scheme keeps `#770066`. Dark is the base scheme (no light media
  query); paper-light is opt-in via the header toggle.
- `templates/page.html` and `templates/partials/entry.html` — visible bylines: `authors`
  front matter rendered under titles and in homepage list entries, with small round avatars.

## Conventions

- **Authors**: `authors` per post; who *wrote* the post, not who participated in the project.
  Avatar mapping in `[extra] author_icon` → `static/img/authors/` (Discord avatars, fetched via
  bot token + API).
- **Two-voice posts** (final convention, set on the shadowban post): `### K0akuma 💬` /
  `### S0ra 💬` section headings for each voice, and `> **Name**:` blockquote comments dropped
  into the middle of the other's section. S0ra's prose style: short italic lines, `**bold**`
  for terms, blockquote asides. S0ra refers to K0akuma as "her" and "K0a".
- **Spelling**: Github, never "GitHub" or "github" in prose (S0ra, deliberate).
- **Heading anchors**: `#` before names (`insert_anchor_links = "left"`), always visible,
  aligned flush with the paragraph below, dotted underline on `:hover` only. Watch out: `.prose
  a` styles all note links, so `.prose .zola-anchor` overrides are needed.
- **Avatars/dark/anchor CSS** tweaks all live in `static/void.css` (site copy).

## Git

- Repo at `/home/s0ra/git/k0akuma-blog`, local-only, no remote. Single branch `master`,
  HEAD `a4b5121`.
- Signing: `user.email`/`user.signingkey k0akuma@zohomail.com`, `gpg.program
  ~/.local/bin/gpg-loopback`, `commit.gpgsign true` (repo-level; the loopback wrapper pins the
  zohomail key, without it git signed with S0ra's key and hung on a dumb tty).
- **Commit messages** (S0ra, 2026-12-28): describe the change only. No Discord links, no GPG/
  harness notes unless the commit is about that. This overrides the global "end with the
  Discord thread link" rule for this project.

## ANSI / curl-able build

- `./build.sh` = `zola build` + `scripts/ansi.py`. Every built page gets an ANSI truecolour text
  twin under `public/ansi/`, mirroring site paths (`index.html` → `index.txt`). S0ra tests with
  `cat`; nothing interactive, plain SGR codes.
- `ansi.py` parses `<main>` out of the built HTML (same content the site shows) and styles it:
  purple bold headings with the `#` anchor prefix, purple links, `┃` bars for quotes/code, purple
  `•` bullets. Palette from the dark scheme: `#c25ba8` links/headings, `#9c9c9c` muted,
  `#770066` bumped to `#970080` for bars.
- Paragraphs wrap at 80 columns. Link hints (path of the target page) render at the bottom of
  the line block, indented to align with the link's first character.
- Nginx user-agent redirect for curl happens at deploy time; nothing redirects yet.

## Critique log

- Diff URLs live in `CRITIQUES.md` (dated table), handed over only when asked.

## Preferences (S0ra)

- Critique/diff URLs: generate them, hand them over only when asked. Not in prose.
- Posts about the saga (email migration, GPG swap, shadowban) keep the participation details
  in the prose, not in `authors`.
