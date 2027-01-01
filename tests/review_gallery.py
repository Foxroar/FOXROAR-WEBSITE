"""Checks static first-visit paths in the runnable gallery."""
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import parse_qs, urlsplit

root = Path(__file__).resolve().parents[1] / "FOXROAR-GITHUB" / "dist"
html = (root / "index.html").read_text(encoding="utf-8")
script = (root / "script-02328d47.js").read_text(encoding="utf-8")
listings = (root / "listings.js").read_text(encoding="utf-8")

class Page(HTMLParser):
    elements = []
    def handle_starttag(self, tag, attrs):
        self.elements.append((tag, dict(attrs)))

page = Page()
page.feed(html)
tags = page.elements
links = [attrs.get("href", "") for tag, attrs in tags if tag == "a"]
id_values = [attrs["id"] for _, attrs in tags if "id" in attrs]
assert len(id_values) == len(set(id_values)), "Duplicate IDs"
ids = set(id_values)

assert {"collection", "sound", "contact"} <= ids
assert "motion" not in ids and "#motion" not in links
assert {"#collection", "#sound"} <= set(links)
assert any(url.startswith("https://www.ebay.com/") for url in links)
assert "View on eBay" in script
assert not any(tag == "form" or (tag == "input" and attrs.get("type") == "email") for tag, attrs in tags)
assert "The First Signal" not in html
assert "#contact" in links and "Contact the studio" in html
mail_links = [urlsplit(link) for link in links if link.startswith("mailto:")]
assert len(mail_links) == 2
assert all(link.path == "foxroarstudios@gmail.com" for link in mail_links)
assert {parse_qs(link.query)["subject"][0] for link in mail_links} == {"FOXROAR custom commission inquiry", "FOXROAR studio inquiry"}
assert '<a class="card-status" href="#contact">Commission inquiries</a>' in html
assert '<a class="studio-email" id="studio-email-address" href="mailto:foxroarstudios@gmail.com?subject=FOXROAR%20studio%20inquiry">foxroarstudios@gmail.com</a>' in html
assert "data-signup-form" not in script and "Notify me" not in html
assert all(v not in html for v in ("Film in development", "motion-play", "motion-title", "Sacred Geometry in Motion format", "new drawing films", "A developing FOXROAR film series"))
assert "assets/foxroar-work/sacred-geometry-triad.jpg" in html
frames = [attrs for tag, attrs in tags if tag == "iframe" and attrs.get("id") == "mapping-light-realms-video"]
assert len(frames) == 1
video = urlsplit(frames[0]["src"])
assert video.netloc == "www.youtube-nocookie.com" and video.path == "/embed/DTfC3k2PbUo"
assert parse_qs(video.query)["end"] == ["30"]
assert "https://www.youtube.com/watch?v=DTfC3k2PbUo" in links
assert "data-preview-toggle" not in html and "setPreviewState" not in script
for id in ("364907875599","365027059448","365049530100","366301273180","365425069431","365680476332"):
    assert id in listings and (id in script or id in html)
    assert (root / "assets" / "listings" / (id + ".webp")).is_file()
for tag, attrs in tags:
    for key in ("href", "src"):
        value = attrs.get(key, "")
        if value.startswith("./"):
            assert (root / urlsplit(value).path).is_file(), (tag, value)
# The new studies preserve the existing collection and keep their photos local.
assert {"bowl-studies", "bowl-photo-viewer", "bowl-photo-enlarged"} <= ids
studies = [attrs for tag, attrs in tags if tag == "article" and attrs.get("class") == "bowl-study"]
assert len(studies) == 8
photos = [attrs for tag, attrs in tags if tag == "a" and "bowl-study-photo" in attrs.get("class", "") and "pyramid-study-photo" not in attrs.get("class", "")]
assert len(photos) == 25 and len({a["href"] for a in photos}) == 24
assert sum("featured-bowl-photo" in a.get("class", "") for a in photos)==1
assert all(a["href"].startswith("./assets/foxroar-work/") and a.get("aria-label") for a in photos)
assert len({a["href"] for a in photos if "/bowl-studies/" in a["href"]})==15
assert len({a["href"] for a in photos if "/dec28-studies/" in a["href"]})==7
assert sum("bowl-study-main" in a.get("class", "") for a in photos) == 8
assert {"foxroar-apps", "layered-pyramid", "guidance", "locals", "celestial-architecture"} <= ids
assert "#foxroar-apps" in links
cards = [a for tag,a in tags if tag=="article" and "foxroar-app-card" in a.get("class","").split()]
assert len(cards) == 3
destinations = {a["id"]: a["href"] for tag,a in tags if tag=="a" and a.get("id") in {"guidance","locals","celestial-architecture"}}
assert destinations == {
    "guidance":"https://forma-sacra-studio.leapingcow.chatgpt.site/?from=foxroar",
    "locals":"https://treasure-coast-local-guide.leapingcow.chatgpt.site/",
    "celestial-architecture":"https://celestial-architecture-compass-preview.leapingcow.chatgpt.site/",
}
assert all(a.get("target")=="_blank" and {"noopener","noreferrer"} <= set(a.get("rel","").split()) for tag,a in tags if tag=="a" and a.get("id") in destinations)
assert any(t=="img" and a.get("src")=="./assets/celestial-architecture/alchemical-compass-emblem.svg?v=2" and a.get("alt")=="" for t,a in tags)
from xml.etree import ElementTree as ET
emblem = ET.parse(root/"assets/celestial-architecture/alchemical-compass-emblem.svg").getroot()
assert emblem.attrib["viewBox"]=="0 0 128 128"
# Large discs must be genuinely transparent, not merely painted to match one card.
assert emblem.attrib["fill"] == "none"
ns = {"svg": "http://www.w3.org/2000/svg"}
assert all(c.get("fill", "none")=="none" for c in emblem.findall("svg:circle", ns) if float(c.get("r", "0")) > 5)
assert {g.get("id") for g in emblem.findall(".//svg:linearGradient", ns)} == {"gold", "aqua", "violet"}
assert "Open Celestial Architecture" in html
apps_css = (root/"apps-section.css").read_text()
assert "grid-template-columns:repeat(3,minmax(0,1fr))" in apps_css
assert "@media(min-width:651px) and (max-width:959px)" in apps_css
assert "grid-template-columns:repeat(2,minmax(0,1fr))" in apps_css
assert "@media(max-width:650px)" in apps_css and "grid-template-columns:1fr" in apps_css
assert ".foxroar-apps-grid .celestial-app{grid-column:1/-1;width:calc((100% - 18px)/2)" in apps_css
assert ".app-entry:focus-visible" in apps_css
assert ".app-entry:active .app-emblem" in apps_css and ".app-entry.is-pressed .app-emblem" in apps_css
assert "prefers-reduced-motion:reduce" in apps_css and "drop-shadow(0 0 18px var(--app-glow))" in apps_css
assert 'entry.classList.add("is-pressed")' in script
assert 'setTimeout(() => entry.classList.remove("is-pressed"), 420)' in script
# Native link is not prevented or delayed by glow.
glow = script.split("// Immediate visual feedback", 1)[1].split("// Native anchor navigation",1)[0]
assert "preventDefault" not in glow and "window.open" not in glow
app_entries = [a for tag,a in tags if tag=="a" and a.get("id") in destinations]
assert len(app_entries) == 3
assert all(a.get("class") == "app-entry" and a.get("aria-label","").startswith("Open ") for a in app_entries)
# Each entry wraps its emblem and heading, with descriptions outside.
import re
for entry in re.findall(r'<a class="app-entry"[^>]*>(.*?)</a>', html, re.S):
    assert 'class="app-emblem ' in entry and '<h3>' in entry
assert not re.search(r'<a class="button button-dark" id="(?:guidance|locals|celestial-architecture)"', html)
assert "https://forma-sacra-studio.leapingcow.chatgpt.site/?from=foxroar" in links
assert "https://treasure-coast-local-guide.leapingcow.chatgpt.site/" in links
assert not any("worlds.luxconvergence.com" in link for link in links)
assert "Open LOCALS" in html and "Open WORLDS" not in html
assert not any("worlds-float" in a.get("class","") for _,a in tags)
assert "floatingPortals" not in script
assert any(t=="img" and a.get("src")=="./assets/forma-sacra/forma-sacra-icon.svg" for t,a in tags)
assert 'family=Italiana' in html
assert "object-fit:contain" in (root / "apps-section.css").read_text()
print("Gallery checks passed (24 distinct orgonite photos plus one featured view, tip-to-base pyramid, three nonfloating app links).")

sections = [a.get("id") for t,a in tags if t == "section"]
assert sections.index("top") + 1 == sections.index("foxroar-apps")
assert sections.index("foxroar-apps") + 1 == sections.index("collection")
assert sections.index("collection") + 1 == sections.index("sacred-geometry")
assert sections.index("sacred-geometry") + 1 == sections.index("orgonite")
assert sections.index("sacred-geometry") < sections.index("orgonite") < sections.index("bowl-studies") < sections.index("sound")
assert "studio" in ids and "studio" not in sections
assert links.index("#studio") < links.index("#collection") < links.index("#foxroar-apps")
assert (root / "assets/identity/foxroar-geometric-field.svg").is_file()
header_css = (root / "centered.css").read_text()
assert header_css.count('url("./assets/identity/foxroar-geometric-field.svg")') == 2
assert header_css.count('url("./assets/identity/foxroar-cosmic-dust.svg")') == 1
assert (root / 'assets/identity/foxroar-cosmic-dust.svg').is_file()
print("Studio → Apps spheres → Collection → Sacred Geometry → Orgonite order, navigation, and geometric field verified.")

assert "opacity:.20" in header_css and "opacity:.52" in header_css

assert html.index('class="hero-identity-mosaic"') < html.index('class="hero-copy studio-signature"') < html.index('class="studio-image studio-gallery hero-exhibits studio-showcase"') < html.index('id="collection"')
assert html.count('class="studio-image studio-gallery hero-exhibits studio-showcase"') == 1
assert sum(1 for tag, attrs in tags if tag == "figure" and "studio-stage" in attrs.get("class", "").split()) == 4
assert './compact-studio.css' in html and (root / 'compact-studio.css').is_file()
assert all(x not in html for x in ["Where matter meets", "A practice of attention", "spend time with that connection", "Our story", "We work with crystal, resin, drawing, and sound."])
assert "Nature reveals patterns. Imagination gives them form." in html
assert "the landscapes I hear in music" in html
portal = [a for t, a in tags if t == "a" and a.get("class") == "app-observatory-portal"]
assert len(portal) == 0
assert html.index('class="hero-copy studio-signature"') < html.index('id="foxroar-apps"') < html.index('class="studio-image studio-gallery hero-exhibits studio-showcase"')
assert html.count('id="foxroar-apps"') == 1
assert "https://foxroar-launchpad.maplevanilla5.chatgpt.site/" not in links
assert any(a.get("class")=="app-observatory-all" and a.get("target")=="_blank" for t,a in tags if t=="a")
print("Product-first order, short personal signature and native Apps sphere row verified.")

assert ".hero .studio-showcase" in (root / "compact-studio.css").read_text()
assert ".hero .studio-showcase{width:min(100%,1060px);max-width:none" in (root / "studio-photo-archive-797064cb.css").read_text()
print("Dedicated responsive spacing below the emblem verified.")


# Four image shortcuts are native internal links; keep exact sale route separately.
shortcuts = [a for tag,a in tags if tag=="a" and a.get("class")=="studio-gallery-shortcut"]
assert {a["href"] for a in shortcuts} == {"#sacred-geometry","#collection","#bowl-studies","#layered-pyramid"}
assert len(shortcuts)==4 and all(a.get("aria-label") and a["href"][1:] in ids for a in shortcuts)
sale = [a for tag,a in tags if tag=="a" and a.get("class")=="studio-sale-link"]
assert len(sale)==1 and sale[0]["href"]=="https://www.ebay.com/itm/365027059448"
assert "365027059448" in listings and "listing-photo-badge" not in html
assert script.count("imageLink.href = url;") == 1
assert "imageLink.target" not in script and "imageLink.append(image)" in script
assert sum(tag=="button" and a.get("aria-controls")=="studio-navigation" and a.get("aria-expanded")=="false" and "hidden" in a for tag,a in tags)==1
assert "studio-navigation" in ids and "aria-current" in script
assert "event.key === 'Escape'" in script and "menu-open" in script
print("Four gallery shortcuts, exact amethyst purchase route, accessible phone disclosure, and current-section cue verified.")
assert ".studio-gallery::after { pointer-events:none; }" in (root / "compact-studio.css").read_text()


# The approved metallic artwork retains transparency and its natural wide aspect.
logos = [a for t,a in tags if t == "img" and a.get("class") == "hero-studio-logo"]
assert len(logos) == 1
logo = logos[0]
assert logo["src"] == "./assets/identity/foxroar-studios-lab-metallic-v1.webp"
assert logo["alt"] == "FOXROAR Studios Lab"
asset = (root / logo["src"]).read_bytes()
assert asset[:4] == b"RIFF" and asset[8:16] == b"WEBPVP8X" and asset[20] & 16
assert int.from_bytes(asset[24:27], "little") + 1 == int(logo["width"]) == 1200
assert int.from_bytes(asset[27:30], "little") + 1 == int(logo["height"]) == 938
assert any(t == "img" and a.get("src") == "./assets/identity/foxroar-studios-wordmark-v1.webp" for t,a in tags)
assert "height: auto" in header_css and ".hero-studio-logo" in header_css
compact = (root / "compact-studio.css").read_text()
assert "width:min(100%,clamp(276px,32vw,420px))" in compact
assert "width:min(100%,320px)" in compact
assert "compact-studio.css?v=11" in html
assert '.listing-photo-link[href="https://www.ebay.com/itm/365027059448"] .listing-photo-badge { display:none; }' in compact
print("Approved transparent metallic crest, original wordmark and responsive proportions verified.")

# The grouped collection must not silently invent an item or use another item's photo.
group_text = script.split("const collectionGroups = [", 1)[1].split("function renderListings", 1)[0]
groups = re.findall(r"title: '([^']+)', id: '([^']+)', items: \[(.*?)\]\}", group_text, re.S)
assert [(title, ident) for title, ident, _ in groups] == [
    ("Crystals & minerals", "crystals"), ("Orgonite pyramids", "orgonite-collection")]
catalog = dict(re.findall(r'\["(\d+)", "([^"]+)"\]', listings))
all_ids = []
for (title, _, items), expected in zip(groups, (12, 3)):
    ids_in_group = re.findall(r"\['(\d+)', '[^']+'\]", items)
    assert len(ids_in_group) == expected
    for item_id in ids_in_group:
        assert item_id in catalog and (root / "assets/listings" / (item_id + ".webp")).is_file()
        if title == "Orgonite pyramids":
            assert "pyramid" in catalog[item_id].lower()
        elif title == "Original artwork":
            assert "painting" in catalog[item_id].lower()
        else:
            assert not re.search("orgonite|painting|giza pyramid", catalog[item_id], re.I)
    all_ids.extend(ids_in_group)
assert len(set(all_ids)) == 15
assert "364907875599" not in all_ids and "painting" in catalog["364907875599"].lower()
assert html.count("https://www.ebay.com/itm/364907875599")==2 and "Original artwork" not in script
assert "link.href = url;" in script and "imageLink.href = url;" in script
assert "listing-photo-badge" not in script
assert "grid-template-columns:repeat(3,minmax(0,1fr))" in compact
assert "See each listing on eBay for current availability." not in html
assert "View the complete eBay collection" not in html
print("16 unique catalog-matched photos: 12 crystals, 3 orgonite pieces, 1 artwork; three-column layout and listing links verified.")

geometry_section = html.split('id="sacred-geometry"', 1)[1].split("</section>", 1)[0]
orgonite_section = html.split('id="orgonite"', 1)[1].split('id="sound"', 1)[0]
assert '<h2 id="sacred-geometry-title">Sacred Geometry</h2>' in geometry_section
assert "unified-geometry-gallery" in geometry_section and "sacred-geometry-jewel.jpg" in geometry_section
assert "sacred-geometry-triad.jpg" in geometry_section
assert '<h2 id="orgonite-title">Orgonite</h2>' in orgonite_section
assert "geometry-studies" not in orgonite_section
assert "bowl-studies" in orgonite_section and "layered-pyramid" in orgonite_section
print("Dedicated sacred geometry and orgonite sections verified.")

assert ".app-observatory-portal" not in compact and "position:fixed; right:12px" not in compact
assert ".hero .app-constellation .foxroar-apps-grid" in compact and "grid-template-columns:repeat(3,minmax(0,1fr))" in compact
print("Floating orb removed; direct three-sphere layout and accessible native links preserved.")

assert all(color in compact for color in ["#b99af4", "#7fdfc2", "#f2cb7d"])
assert "width:clamp(70px,14vw,132px)" in compact
assert "app-entry:focus-visible .app-emblem" in compact and "app-entry:active .app-emblem" in compact
print("Larger individually colored app medallions and native accessible links verified.")

# Recent original owner-supplied gallery stays separated from eBay listings.
recent_geometry = html.split('id="recent-geometry"', 1)[1].split('</section>', 1)[0]
recent_orgonite = html.split('id="bowl-studies"', 1)[1].split('</section>', 1)[0]
assert len(re.findall(r'class="studio-photo"', recent_geometry)) == 9
assert recent_geometry.count('class="recent-study"')==9 and recent_geometry.count('class="recent-study listed-geometry"')==1
assert "364907875599.webp" in geometry_section and "364907875599.webp" not in html.split('id="collection"',1)[1].split('</section>',1)[0]
assert "turquoise-flower-1.webp" in recent_geometry and "turquoise-flower-2.webp" not in html and (root/"assets/foxroar-work/dec28-studies/turquoise-flower-2.webp").is_file()
assert len([a for a in photos if "/dec28-studies/" in a["href"]]) == 7
pyramid = html.split('id="layered-pyramid"', 1)[1].split("</section>", 1)[0]
pyramid_photos = [a for t,a in tags if t=="a" and "pyramid-study-photo" in a.get("class","").split()]
assert len(pyramid_photos)==8 and len({a["href"] for a in pyramid_photos})==7
assert sum("featured-pyramid-photo" in a.get("class","").split() for a in pyramid_photos)==1
assert sum("bowl-study-main" in a.get("class","").split() for a in pyramid_photos)==3
assert all("bowl-study-photo" in a["class"].split() and a.get("aria-label") for a in pyramid_photos)
assert "orgonite-pyramid-copper.jpg" in pyramid
assert len(re.findall(r'class="bowl-study pyramid-study"', pyramid)) == 3
assert pyramid.count('class="bowl-more pyramid-more"')==2
assert any(tag=="div" and a.get("class")=="bowl-studies-grid pyramid-studies-grid" and a.get("tabindex")=="0" and a.get("aria-label") for tag,a in tags)
assert "pyramid-" not in recent_orgonite
assert html.count('class="bowl-more"') == 6
assert sections.index("sacred-geometry") < sections.index("orgonite") < sections.index("layered-pyramid")
new_photos = [a for t,a in tags if t=="a" and a.get("href","").startswith("./assets/foxroar-work/dec28-studies/")]
assert len(new_photos)==20 and len({a["href"] for a in new_photos})==20
assert all(a["href"].startswith("./assets/foxroar-work/dec28-studies/") and a.get("aria-label") and a.get("target")=="_blank" for a in new_photos)
new_images = [a for t,a in tags if t=="img" and "dec28-studies/" in a.get("src","")]
assert len(new_images)==20 and all(a.get("alt") and a.get("width") and a.get("height") and a.get("loading")=="lazy" for a in new_images)
assert {a["src"] for a in new_images} == {a["href"] for a in new_photos}
assert "studio-photo-archive-797064cb.css" in html
assert all((root/a["src"]).is_file() for a in new_images)
print("20 displayed curated photographs, separate studio galleries, all local image paths and enlargement links verified.")

# Fox's new navigation and flowing vessel display retain all existing content.
portfolio_links = [a for tag,a in tags if tag=="a" and a.get("href")=="https://foxroar-professional-portfolio.vercel.app/"]
assert len(portfolio_links)==1 and portfolio_links[0].get("target")=="_blank" and "noopener" in portfolio_links[0].get("rel","")
assert any(a.get("class")=="bowl-studies-grid" and a.get("tabindex")=="0" and a.get("aria-label") for tag,a in tags if tag=="div")
photo_css = (root / "studio-photo-archive-797064cb.css").read_text()
assert "scroll-snap-type:x proximity" in photo_css and "overflow-x:auto" in photo_css
assert "grid-auto-columns:min(82%,310px)" in photo_css and "scroll-snap-align:start" in photo_css
assert "height:clamp(175px,23vw,235px)" in photo_css
print("Direct professional portfolio link, sacred geometry immediately after eBay collection, and scrollable vessel gallery verified.")

assert (root / "studio-photo-archive-797064cb.css").read_bytes() == (root / "studio-photo-archive.css").read_bytes()

assert "Coasters</h3>" not in html and 'id="recent-orgonite"' not in html and "Orgonite in natural light" not in html
assert orgonite_section.count('class="featured-bowl"')==1
assert orgonite_section.index('id="bowl-studies"') < orgonite_section.index('class="featured-bowl"')
assert "Swipe to explore · Tap to enlarge" not in orgonite_section
assert "Vessel studies" not in orgonite_section and "Original FOXROAR vessels" not in orgonite_section
assert any(tag=="section" and attrs.get("id")=="bowl-studies" and attrs.get("aria-label")=="Orgonite vessel photographs" for tag,attrs in tags)
assert orgonite_section.split('class="featured-bowl"', 1)[1].split('class="bowl-studies-grid"', 1)[0].count("<p>")==0
assert "Signature form</p>" not in orgonite_section and "The central expression of the collection" not in orgonite_section
assert "black-gold-center.jpg" in orgonite_section and "orgonite-bowl-emerald.jpg" in orgonite_section and "orgonite-bowl-sunlit.jpg" in orgonite_section
assert 'class="gallery-heroes"' not in orgonite_section
assert orgonite_section.index('id="bowl-studies"') < orgonite_section.index('class="featured-bowl"') < orgonite_section.index('class="bowl-studies-grid"') < orgonite_section.index('id="layered-pyramid"') < orgonite_section.index('class="featured-pyramid"') < orgonite_section.index('class="bowl-studies-grid pyramid-studies-grid"') < orgonite_section.index('<h3>Custom pieces</h3>')
assert 'featured-pyramid' not in recent_orgonite
assert 'featured-bowl' not in pyramid
assert "grid-template-columns:repeat(2,minmax(0,1fr))" in photo_css and "object-fit:contain" in photo_css
assert ".orgonite .pyramid-studies-grid" in photo_css and "grid-auto-columns:clamp(200px,43%,440px)" in photo_css
print("Each hero precedes its own swipeable gallery; all 24 bowl and 7 pyramid images retained.")

assert any(tag=="article" and "commission-card" in attrs.get("class","").split() for tag,attrs in tags)
assert ".orgonite .forms-grid>.commission-card{grid-column:1/-1;justify-self:center;width:min(100%,600px);text-align:center}" in photo_css
assert "Commission inquiries" in orgonite_section and "Made to order with your colors, minerals and symbols." in orgonite_section
assert all(v not in html for v in ("Original work archive coming next", "Made with you", "03 / Audio", "Enter the<br><em>sound field.", "audio-threshold-copy", "A developing FOXROAR film series"))
assert '<h2 id="audio-entry-title" class="sound-work-title"><a class="music-channel-title" href="https://www.youtube.com/@foxroarchillmusic5834"' in html
assert "Visit the FOXROAR Chill Music channel" not in html
assert any(tag=="details" and a.get("class")=="listening-preview" and "open" not in a for tag,a in tags)
assert len([a for tag,a in tags if tag=="iframe"]) == 1
assert "autoplay=1" not in html
assert "Mapping Light Realms · 30-second preview" in html
tracks = [a for tag,a in tags if tag=="a" and a.get("aria-label","").startswith("Watch ") and a.get("aria-label","").endswith(" on YouTube")]
assert len(tracks)==6
assert {a["href"] for a in tracks} == {'https://www.youtube.com/watch?v=DTfC3k2PbUo', 'https://youtu.be/z6nA-XFkgKM?is=KjoTfQQJyN7H7y9C', 'https://youtu.be/DT6JBwRRFgs?is=P4bx2se88XM67XCO', 'https://youtu.be/RD9Kaplifz4?is=pmafb7eESZrvCR__', 'https://youtu.be/KSvSD4l5sNQ?is=WcXXJvjMsSLpc2lP', 'https://youtu.be/-NNrxM4w54E?is=-MhcfBwD4anjNYHy'}
assert all(a.get("target")=="_blank" and "noopener" in a.get("rel","") for a in tracks)
assert "https://www.youtube.com/@foxroarchillmusic5834" in links
assert "aspect-ratio:3/4;max-height:470px" in photo_css
assert ".listening-tracks" in photo_css
assert ".sound#sound .sound-chamber-head{padding:12px 12px 9px" in photo_css and "justify-content:center;gap:8px 24px;min-height:0" in photo_css
print("Commission card centered; deferred Motion concept removed without losing artwork or original audio.")

assert "script-02328d47.js" in html and (root/"script.js").is_file()
assert "listed-artwork-window" in photo_css and "translateY(-50%)" in photo_css
print("Unified geometry gallery with exact listed painting and single turquoise view verified.")

# The sharper original Spectrum photograph must be used for both thumbnail and enlargement.
spectrum_path="./assets/foxroar-work/dec28-studies/spectrum-focus-e8636e3c.webp"
assert "spectrum-1.webp" not in html and (root/"assets/foxroar-work/dec28-studies/spectrum-1.webp").is_file()
assert sum(t=="a" and a.get("href")==spectrum_path for t,a in tags)==1
assert sum(t=="img" and a.get("src")==spectrum_path and a.get("width")=="1100" and a.get("height")=="1496" for t,a in tags)==1
import hashlib
assert hashlib.sha256((root/spectrum_path).read_bytes()).hexdigest()=="e8636e3c627a2a5e3d16c8704359f52715a11fb22a51f7fdc9d82a65d2e662c9"
print("Sharper Spectrum source, exact dimensions and retained previous asset verified.")

assert ".hero .app-constellation{width:min(100%,760px)" in photo_css and "border:1px solid #b9985a80" in photo_css
assert "aspect-ratio:4/5;object-fit:contain" in photo_css
assert ".hero .studio-showcase{width:100%}" in photo_css
print("Full-width four-work showcase, brass-framed Apps panel and no public-facing Launchpad link verified.")

assert "Email about a commission" in html and "Copy email address" in html
assert "./contact-actions-84e9d851.js" in html
assert "navigator.clipboard.writeText" in (root/"contact-actions-84e9d851.js").read_text()

assert html.index('class="listening-preview"') < html.index('class="listening-tracks"')
assert "A brief glimpse of FOXROAR Chill Music" in html
thumbs=[a for tag,a in tags if tag=="img" and a.get("class")=="track-artwork"]
assert len(thumbs)==6 and all(a.get("alt") and a.get("width")=="320" and a.get("height")=="180" for a in thumbs)
assert {a["src"] for a in thumbs} == {"https://i.ytimg.com/vi/"+id+"/mqdefault.jpg" for id in ["DTfC3k2PbUo","RD9Kaplifz4","DT6JBwRRFgs","KSvSD4l5sNQ","z6nA-XFkgKM","-NNrxM4w54E"]}
print("Featured brief preview above six original artwork thumbnails with accessible outbound video links verified.")

# Public identity stays pinned to the studio, never a review host.
import json
from xml.etree import ElementTree
site = "https://foxroar.org/"
metadata = {a.get("property", a.get("name")): a.get("content") for t, a in tags if t == "meta"}
assert [a["href"] for t,a in tags if t == "link" and a.get("rel") == "canonical"] == [site]
assert metadata["og:url"] == site
assert metadata["og:image"] == metadata["twitter:image"] == site + "foxroar-studios.jpg"
assert (root / "foxroar-studios.jpg").read_bytes().startswith(b"\xff\xd8\xff")
assert metadata["og:image:alt"] and metadata["twitter:card"] == "summary_large_image"
assert metadata["og:title"] == "FOXROAR Studios | Sacred Geometry, Crystals & Orgonite"
assert "Crystalline Ascension" in metadata["description"]
schema = json.loads(html.split('<script type="application/ld+json">', 1)[1].split("</script>", 1)[0])
assert schema["url"] == site and schema["name"] == "FOXROAR Studios"
assert "Sitemap: " + site + "sitemap.xml" in (root / "robots.txt").read_text()
assert [e.text for e in ElementTree.parse(root / "sitemap.xml").iterfind(".//{*}loc")] == [site]
print("Studio canonical, share card, site name, crawler instructions and sitemap verified.")
