"""Check social-sharing metadata after `npm run build`."""

from collections import Counter
from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlparse


class Metadata(HTMLParser):
    def __init__(self):
        super().__init__()
        self.tags = {}

    def handle_starttag(self, tag, attrs):
        attributes = dict(attrs)
        if tag == "meta":
            key = attributes.get("property", attributes.get("name", ""))
            self.tags[key] = attributes.get("content", "")


counts = Counter()
for page in sorted(Path("dist").rglob("*.html")):
    # The standalone CMS admin shell does not use the public site layout.
    if page == Path("dist/decapcms/index.html"):
        continue
    metadata = Metadata()
    metadata.feed(page.read_text())
    tags = metadata.tags
    image = tags.get("og:image", "")
    assert image, f"Missing social image: {page}"
    assert "/default." not in image, f"Template image remains: {page}"
    assert image.startswith("https://"), (page, image)
    image_file = None
    if image.startswith("https://abmprospector.co.uk/"):
        image_file = Path("dist") / unquote(urlparse(image).path).lstrip("/")
        assert image_file.is_file(), f"Missing generated image: {image_file}"
    assert tags.get("twitter:card") == "summary_large_image", page
    assert not any(
        "arthelokyo" in value
        for key, value in tags.items()
        if key.startswith("twitter:")
    ), f"Template author remains: {page}"
    if "abm-prospector-social." in image:
        assert tags.get("og:image:width") == "1200", page
        assert tags.get("og:image:height") == "630", page
        counts["branded default"] += 1
    else:
        counts["page-specific image"] += 1
    if page == Path("dist/index.html"):
        print(f"Homepage social image: {image}")
        print(f"Generated file: {image_file}")

assert counts["branded default"] > 0
assert counts["page-specific image"] > 0
print(f"PASS: {sum(counts.values())} public pages checked: {dict(counts)}")
