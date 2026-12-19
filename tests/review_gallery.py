"""Checks static first-visit paths in the runnable gallery."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

root = Path(__file__).resolve().parents[1] / "FOXROAR-GITHUB" / "dist"
html = (root / "index.html").read_text(encoding="utf-8")
script = (root / "script.js").read_text(encoding="utf-8")
listings = (root / "listings.js").read_text(encoding="utf-8")

class Page(HTMLParser):
    elements = []
    def handle_starttag(self, tag, attrs):
        self.elements.append((tag, dict(attrs)))

page = Page()
page.feed(html)
tags = page.elements
links = [attrs.get("href", "") for tag, attrs in tags if tag == "a"]
ids = {attrs["id"] for _, attrs in tags if "id" in attrs}

assert {"collection", "sound", "motion", "contact"} <= ids
assert {"#collection", "#sound"} <= set(links)
assert any(url.startswith("https://www.ebay.com/") for url in links)
assert "View on eBay" in script
assert not any(tag == "form" or (tag == "input" and attrs.get("type") == "email") for tag, attrs in tags)
assert "The studio list will open with The First Signal." in html
assert "data-signup-form" not in script and "Notify me" not in html
assert "Film in development" in html and "motion-play" not in html
assert "assets/foxroar-work/sacred-geometry-triad.jpg" in html
frames = [attrs for tag, attrs in tags if tag == "iframe" and attrs.get("id") == "mapping-light-realms-video"]
assert len(frames) == 1
video = urlsplit(frames[0]["src"])
assert video.netloc == "www.youtube-nocookie.com" and video.path == "/embed/DTfC3k2PbUo"
assert parse_qs(video.query)["end"] == ["30"]
assert "https://www.youtube.com/watch?v=DTfC3k2PbUo" in links
assert "data-preview-toggle" not in html and "setPreviewState" not in script
for id in ("364907875599","365027059448","365049530100","366301273180","365425069431","365680476332"):
    assert id in listings and id in script
    assert (root / "assets" / "listings" / (id + ".webp")).is_file()
for tag, attrs in tags:
    for key in ("href", "src"):
        value = attrs.get(key, "")
        if value.startswith("./"):
            assert (root / urlsplit(value).path).is_file(), (tag, value)
print("Gallery checks passed.")
