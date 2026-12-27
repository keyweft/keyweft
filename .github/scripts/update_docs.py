"""Puts a release's docs into the book: the public repository's side.

    update_docs.py TAG DIR < published-tags
    update_docs.py --check-tag TAG

DIR holds the release's docs zip and SHA256SUMS; the published releases'
tags come on standard input, one a line. Only the pages listed in PAGES are
ever written, under docs/reference/generated, and only over pages that say
they are generated. Anything unexpected in the zip stops it, with nothing
written. Run from the repository's root.
"""

import hashlib
import re
import stat
import sys
import zipfile
from pathlib import Path

PAGES = {"docs/options.md": "options.md", "docs/keys.md": "keys.md"}
TARGET = Path("docs/reference/generated")
MARKER = "<!-- Generated from keyweft's source for each release. Do not edit. -->\n"
MAX_PAGE = 1 << 20
MAX_ZIP = 4 << 20
TAG = re.compile(r"v([0-9]{1,6})\.([0-9]{1,6})\.([0-9]{1,6})(?:-([0-9A-Za-z.]{1,64}))?\Z")


class Refused(Exception):
    pass


def version(tag):
    """What `tag` sorts by, as Semantic Versioning orders, or None."""
    m = TAG.match(tag)
    if not m:
        return None
    pre = m.group(4)
    # A release comes after its prereleases; numbers before words.
    parts = [] if pre is None else [
        (0, int(p), "") if p.isdigit() else (1, 0, p) for p in pre.split(".")]
    return (*(int(m.group(i)) for i in (1, 2, 3)), pre is None, parts)


def newer_published(tag, published):
    mine = version(tag)
    return any(version(t) is not None and version(t) > mine for t in published)


def read_pages(tag, directory):
    """The pages in the release's zip, by the name each is written to."""
    name = f"keyweft-{tag}-docs.zip"
    archive = Path(directory) / name
    if archive.stat().st_size > MAX_ZIP:
        raise Refused(f"{name} is too large")
    sums = (Path(directory) / "SHA256SUMS").read_text(encoding="utf-8")
    listed = [line.split()[0] for line in sums.splitlines()
              if line.split()[1:] in ([name], [f"*{name}"])]
    if listed != [hashlib.sha256(archive.read_bytes()).hexdigest()]:
        raise Refused(f"{name} doesn't match SHA256SUMS")
    pages = {}
    with zipfile.ZipFile(archive) as z:
        entries = z.infolist()
        if sorted(e.filename for e in entries) != sorted(PAGES):
            raise Refused(f"{name} must hold {', '.join(sorted(PAGES))} and nothing else")
        for e in entries:
            kind = stat.S_IFMT(e.external_attr >> 16)
            if kind not in (0, stat.S_IFREG) or e.flag_bits & 1:
                raise Refused(f"{e.filename} isn't a plain file")
            with z.open(e) as f:
                data = f.read(MAX_PAGE + 1)
            if len(data) > MAX_PAGE:
                raise Refused(f"{e.filename} is too large")
            try:
                text = data.decode("utf-8")
            except UnicodeDecodeError:
                raise Refused(f"{e.filename} isn't UTF-8") from None
            if not text.startswith(MARKER):
                raise Refused(f"{e.filename} doesn't say it is generated")
            pages[PAGES[e.filename]] = data
    return pages


def check_targets(root):
    """Stops before writing over anything a person wrote."""
    folder = root / TARGET
    for part in [*reversed(TARGET.parents), TARGET]:
        if (root / part).is_symlink():
            raise Refused(f"{part} is a link")
    if not folder.is_dir():
        raise Refused(f"{TARGET} isn't there")
    for name in PAGES.values():
        page = folder / name
        if page.is_symlink() or (page.exists() and not page.is_file()):
            raise Refused(f"{TARGET / name} isn't a plain file")
        if page.exists() and not page.read_bytes().startswith(MARKER.encode()):
            raise Refused(f"{TARGET / name} was written by hand: move it out of the way")


def update(tag, directory, published, root=Path(".")):
    """Writes `tag`'s pages unless a newer release is published. Returns
    what happened."""
    if version(tag) is None:
        raise Refused("the tag is not vMAJOR.MINOR.PATCH")
    if newer_published(tag, published):
        return f"a newer release than {tag} is published: nothing to do"
    pages = read_pages(tag, directory)
    check_targets(root)
    for name, data in pages.items():
        (root / TARGET / name).write_bytes(data)
    return f"wrote {', '.join(sorted(pages))} from {tag}"


def main(args):
    # Asked before the tag is put into a file name or a pattern.
    if len(args) == 2 and args[0] == "--check-tag":
        if version(args[1]) is None:
            sys.exit("::error::the tag is not vMAJOR.MINOR.PATCH")
        return
    if len(args) != 2:
        sys.exit(__doc__)
    try:
        print(update(args[0], args[1], sys.stdin.read().split()))
    except (Refused, OSError, zipfile.BadZipFile) as e:
        sys.exit(f"::error::{e}")


if __name__ == "__main__":
    main(sys.argv[1:])
