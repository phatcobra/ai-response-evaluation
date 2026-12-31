"""Check the offline dashboard in a checkout and again in the Pages artifact."""

import os
import unittest
from html.parser import HTMLParser
from pathlib import Path

SOURCE = Path(__file__).resolve().parents[1]
SITE = Path(os.environ.get("PAGES_ROOT", SOURCE))
DOWNLOADS = {"shortlist-study.pdf", "coverage.png", "data/coverage.csv"}
# Keep the second study's CSV available at its original public URL.
PUBLIC = DOWNLOADS | {"index.html", "data/shortlists.csv"}


class DashboardLinks(HTMLParser):
    def __init__(self) -> None:
        super().__init__()
        self.links: set[str | None] = set()

    def handle_starttag(self, tag: str, attrs: list[tuple[str, str | None]]) -> None:
        self.links.update(value for key, value in attrs if key in {"href", "src"})


class TestPages(unittest.TestCase):
    def test_dashboard_downloads(self) -> None:
        parser = DashboardLinks()
        parser.feed((SITE / "index.html").read_text(encoding="utf-8"))
        parser.close()
        self.assertEqual(parser.links, DOWNLOADS)
        self.assertTrue((SITE / "coverage.png").read_bytes().startswith(b"\x89PNG\r\n\x1a\n"))
        self.assertTrue((SITE / "shortlist-study.pdf").read_bytes().startswith(b"%PDF-"))

    def test_only_reviewed_assets_are_staged(self) -> None:
        if SITE != SOURCE:
            staged = {
                p.relative_to(SITE).as_posix()
                for p in SITE.rglob("*")
                if p.is_symlink() or not p.is_dir()
            }
            self.assertEqual(staged, PUBLIC)
        for asset in PUBLIC:
            with self.subTest(asset=asset):
                path = SITE / asset
                self.assertFalse(path.is_symlink())
                self.assertGreater(path.stat().st_size, 0)
                self.assertEqual(path.read_bytes(), (SOURCE / asset).read_bytes())
