<h1>
  <picture>
    <source media="(prefers-color-scheme: dark)" srcset="assets/logo/keyweft-logo-dark.svg">
    <img src="assets/logo/keyweft-logo.svg" alt="keyweft" height="64">
  </picture>
</h1>

keyweft is a keyboard-first web browser with its own engine. Every action has a
key, in the spirit of vim: tabs, profiles, workspaces, bookmarks and layouts are
all driven from the keyboard.

> **Status:** early development. The first pre-releases are on the
> [Releases](https://github.com/keyweft/keyweft/releases) page, for 64-bit
> Windows. Many sites don't work yet; each release's notes say what to expect.

Tried it and a page looks wrong? [Tell us which one](https://github.com/keyweft/keyweft/issues/new?template=page.yml):
those reports decide what gets built next.

Planned platforms, in order: Windows, then macOS, then Linux.

## What lives here

This is keyweft's public home: the user guide, the issue tracker and
the release downloads. keyweft's source code is not open source and is not
in this repository.

- **User guide:** the `docs/` folder, published as a website once GitHub Pages is on.
- **Bugs and feature requests:** [open an issue](https://github.com/keyweft/keyweft/issues/new/choose).
  keyweft will have a "Send feedback" button (and a `:feedback` command) that opens the
  same forms with your keyweft version and OS filled in. You review everything before
  you submit.
- **Security problems:** please don't open a public issue. See [SECURITY.md](SECURITY.md).

## Contributing

Fixes and additions to the guide are welcome as pull requests. See
[CONTRIBUTING.md](CONTRIBUTING.md).

## Licence

- Documentation in this repository is licensed under
  [Creative Commons Attribution 4.0 International (CC BY 4.0)](LICENSE).
- Code examples in the documentation (configuration lines, userscript samples)
  are licensed under [MIT No Attribution (MIT-0)](LICENSE-SNIPPETS), so you can
  copy them into your own setup freely.
- The keyweft application itself is proprietary software and is not covered by
  either licence.
- The keyweft name and logo are not covered by either licence. See
  [assets/logo](assets/logo/README.md).
