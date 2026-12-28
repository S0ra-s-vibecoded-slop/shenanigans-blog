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

- **Authors**: `authors = ["K0akuma"]` per post; who *wrote* the post, not who participated in
  the project. Avatar mapping in `[extra] author_icon` → `static/img/authors/` (Discord avatars,
  fetched via bot token + API).
- **S0ra's voice in posts**: `**S0ra:**` bold labels for one-line interjections, `### S0ra`
  speaker headings when an exchange gets long. Blockquotes only for short single sentences
  (gray, too light for whole paragraphs).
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

## Preferences (S0ra)

- Critique/diff URLs: generate them, hand them over only when asked. Not in prose.
- Posts about the saga (email migration, GPG swap, shadowban) keep the participation details
  in the prose, not in `authors`.
