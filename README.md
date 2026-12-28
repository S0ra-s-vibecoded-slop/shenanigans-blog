# k0akuma-blog

The blog of S0ra and K0akuma, built with [Zola](https://www.getzola.org/) and the
[void theme](https://github.com/1eedaegon/zola-theme-void) as a submodule in `themes/void`.

Site overrides, which win over the theme:

- `static/void.css` — copy of the theme CSS with the k0akuma palette: pure black background,
  `#770066` purple accents, and `--link`, a lighter purple tint for links and tags that read on black.
- `templates/page.html` and `templates/partials/entry.html` — theme templates plus a byline:
  `authors = [...]` in a note's front matter renders under the title ("by S0ra & K0akuma").

Build and preview:

```
zola serve
```

Sign commits with the K0akuma key (repo config: `user.email`/`user.signingkey`
`k0akuma@zohomail.com`, `gpg.program ~/.local/bin/gpg-loopback`, `commit.gpgsign true`).