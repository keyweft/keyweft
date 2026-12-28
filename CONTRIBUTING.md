# Contributing to keyweft

Thanks for helping. keyweft's source code is not public, so contributions here
are about the documentation and about telling us what to fix or build.

## Reporting bugs and requesting features

Use the [issue forms](https://github.com/keyweft/keyweft/issues/new/choose).
There is one for a page that doesn't work in keyweft, one for a problem
with keyweft itself, and one for requests.
Once keyweft has its **Send feedback** button and `:feedback` command, they
will open the same forms with your version and OS already filled in.

Before you submit, please:

- search existing issues first,
- leave out addresses of private pages, account names and anything else personal,
- keep one problem per issue.

Questions and open-ended ideas belong in
[Discussions](https://github.com/keyweft/keyweft/discussions).

Security problems: see [SECURITY.md](SECURITY.md). Please don't file them as issues.

## Improving the docs

The guide is written in Markdown and built with [mdBook](https://rust-lang.github.io/mdBook/).

1. Fork the repository and edit files under `docs/`.
2. Preview locally:

   ```sh
   cargo install --locked mdbook
   mdbook serve --open
   ```

3. Open a pull request. A check builds the book to catch broken pages.

Please don't edit `docs/reference/generated/`. Those pages are generated from
keyweft's source and overwritten on every update. If something there is wrong,
open an issue instead.

By contributing, you agree that your documentation changes are licensed under
CC BY 4.0, and code examples under MIT-0, as described in the README.
