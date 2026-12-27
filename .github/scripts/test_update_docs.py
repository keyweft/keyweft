"""Tests of update_docs.py, with no network:

    python3 .github/scripts/test_update_docs.py
"""

import hashlib
import shutil
import stat
import subprocess
import sys
import tempfile
import unittest
import warnings
import zipfile
from pathlib import Path

sys.dont_write_bytecode = True
sys.path.insert(0, str(Path(__file__).resolve().parent))
import update_docs  # noqa: E402
from update_docs import MARKER, TARGET, Refused  # noqa: E402

GOOD = {"docs/options.md": MARKER + "# Options\n", "docs/keys.md": MARKER + "# Keys\n"}


class Update(unittest.TestCase):
    def setUp(self):
        self.dir = Path(tempfile.mkdtemp())
        self.addCleanup(shutil.rmtree, self.dir)
        self.release = self.dir / "release"
        self.release.mkdir()
        (self.dir / TARGET).mkdir(parents=True)
        (self.dir / TARGET / "index.md").write_text("by hand\n")
        for name in ["options.md", "keys.md"]:
            (self.dir / TARGET / name).write_text(MARKER + "old\n")

    def build(self, entries, tag="v0.0.2", sums=None):
        archive = self.release / f"keyweft-{tag}-docs.zip"
        with warnings.catch_warnings(), zipfile.ZipFile(archive, "w") as z:
            warnings.simplefilter("ignore")  # a name twice
            for name, data in entries:
                z.writestr(name, data)
        digest = hashlib.sha256(archive.read_bytes()).hexdigest()
        (self.release / "SHA256SUMS").write_text(sums or f"{digest} *{archive.name}\n")

    def update(self, tag="v0.0.2", published=("v0.0.1", "v0.0.2")):
        return update_docs.update(tag, self.release, published, self.dir)

    def page(self, name):
        return (self.dir / TARGET / name).read_text()

    def untouched(self):
        self.assertEqual(self.page("options.md"), MARKER + "old\n")
        self.assertEqual(self.page("keys.md"), MARKER + "old\n")
        self.assertEqual(self.page("index.md"), "by hand\n")

    def test_the_pages_are_written_and_nothing_else(self):
        self.build(GOOD.items())
        self.update()
        self.assertEqual(self.page("options.md"), GOOD["docs/options.md"])
        self.assertEqual(self.page("keys.md"), GOOD["docs/keys.md"])
        self.assertEqual(self.page("index.md"), "by hand\n")
        files = sorted(p.name for p in (self.dir / TARGET).iterdir())
        self.assertEqual(files, ["index.md", "keys.md", "options.md"])

    def test_bad_archives_write_nothing(self):
        good = list(GOOD.items())
        link = zipfile.ZipInfo("docs/keys.md")
        link.external_attr = (stat.S_IFLNK | 0o777) << 16
        cases = {
            "one missing": good[:1],
            "one more": good + [("docs/x.md", MARKER)],
            "a path out": good[:1] + [("../keys.md", MARKER)],
            "twice": good + good[:1],
            "a link": good[:1] + [(link, "/etc/passwd")],
            "too large": good[:1] + [("docs/keys.md", MARKER + "x" * (1 << 20))],
            "not text": good[:1] + [("docs/keys.md", MARKER.encode() + b"\xff")],
            "not marked": good[:1] + [("docs/keys.md", "# Keys\n")],
        }
        for what, entries in cases.items():
            with self.subTest(what):
                self.build(entries)
                self.assertRaises(Refused, self.update)
                self.untouched()
        for sums in ["0" * 64 + " *keyweft-v0.0.2-docs.zip\n", "nothing\n"]:
            self.build(good, sums=sums)
            self.assertRaises(Refused, self.update)
            self.untouched()

    def test_a_page_written_by_hand_is_left(self):
        self.build(GOOD.items())
        (self.dir / TARGET / "keys.md").write_text("my notes\n")
        self.assertRaises(Refused, self.update)
        self.assertEqual(self.page("options.md"), MARKER + "old\n")
        self.assertEqual(self.page("keys.md"), "my notes\n")

    def test_an_older_release_changes_nothing(self):
        for newer in ["v0.0.3", "v0.1.0-rc.1"]:
            self.assertIn("nothing to do", self.update(published=("v0.0.2", newer)))
        self.untouched()

    def test_versions_sort_as_semver_does(self):
        order = ["v0.0.9", "v0.0.10-alpha", "v0.0.10-rc.2", "v0.0.10-rc.10", "v0.0.10", "v1.0.0"]
        self.assertEqual(sorted(order[::-1], key=update_docs.version), order)
        for tag in ["main", "v1", "v1.0.0; rm -rf .", "v1.0.0-../x"]:
            self.assertIsNone(update_docs.version(tag), tag)
            self.assertRaises(Refused, self.update, tag)

    def test_the_tag_is_checked_before_anything_uses_it(self):
        def check(tag):
            return subprocess.run(
                [sys.executable, "-I", "-B", update_docs.__file__, "--check-tag", tag],
                capture_output=True).returncode

        for tag in ["v0.0.1", "v1.2.3-rc.1"]:
            self.assertEqual(check(tag), 0, tag)
        for tag in ["", "main", "v1", "v1.0.0*", "v1.0.0 --clobber", "v1.0.0-../x",
                    "v1.0.0\n", "v\u0661.0.0"]:
            self.assertNotEqual(check(tag), 0, repr(tag))
        workflow = Path(__file__).resolve().parents[1] / "workflows/release-docs.yml"
        text = workflow.read_text(encoding="utf-8")
        self.assertLess(text.index("--check-tag"), text.index("gh release download"))


if __name__ == "__main__":
    unittest.main()
