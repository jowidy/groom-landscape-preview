"""Check public HTML and its local assets before publishing to GitHub Pages."""

from html.parser import HTMLParser
from pathlib import Path
from urllib.parse import unquote, urlsplit


SITE = Path(__file__).resolve().parents[1] / "site"
PUBLISHABLE_FILES = {
    ".avif", ".css", ".gif", ".html", ".ico", ".jpeg", ".jpg", ".js",
    ".png", ".svg", ".webp", ".woff2",
}
FONT_LICENSES = {"dm-sans-OFL.txt", "newsreader-OFL.txt"}
VIDEO_PREVIEW_FILES = {"reviews/v04/assets/groom-hero-review.mp4", "reviews/v05/assets/groom-hero-review.mp4", "reviews/v06/assets/groom-hero-review.mp4"}


class PreviewPage(HTMLParser):
    def __init__(self):
        super().__init__()
        self.references = []
        self.noindex = False

    def handle_starttag(self, tag, attributes):
        attrs = dict(attributes)
        if tag == "meta" and attrs.get("name", "").lower() == "robots":
            directives = attrs.get("content", "").lower().replace(",", " ").split()
            self.noindex = self.noindex or "noindex" in directives

        self.references.extend(attrs[key] for key in ("href", "src", "poster") if attrs.get(key))
        for candidate in (attrs.get("srcset") or "").split(","):
            parts = candidate.split()
            if parts:
                self.references.append(parts[0])


def main():
    errors = []
    files = sorted(SITE.rglob("*"))
    pages = [path for path in files if path.is_file() and path.suffix == ".html"]
    if not (SITE / "index.html").is_file():
        errors.append("site/index.html is missing")

    for path in files:
        relative = path.relative_to(SITE)
        if path.is_symlink() or any(part.startswith(".") for part in relative.parts):
            errors.append(f"{relative}: linked or hidden files cannot be published")
        elif path.is_file() and path.suffix.lower() not in PUBLISHABLE_FILES and path.name not in FONT_LICENSES and relative.as_posix() not in VIDEO_PREVIEW_FILES:
            errors.append(f"{relative}: file type is outside the preview asset list")

    for path in pages:
        relative = path.relative_to(SITE)
        page = PreviewPage()
        page.feed(path.read_text(encoding="utf-8"))
        if not page.noindex:
            errors.append(f"{relative}: add a robots noindex directive")
        for reference in page.references:
            url = urlsplit(reference)
            if url.scheme or url.netloc or not url.path:
                continue
            local_path = unquote(url.path)
            if local_path.startswith("/"):
                errors.append(f"{relative}: {reference} must be relative to the page")
                continue
            target = (path.parent / local_path).resolve()
            if target.is_dir():
                target /= "index.html"
            if not target.is_relative_to(SITE) or not target.is_file():
                errors.append(f"{relative}: missing or out-of-scope reference {reference}")

    if errors:
        raise SystemExit("\n".join(errors))
    print(f"Validated {len(pages)} page(s) and their HTML references.")


if __name__ == "__main__":
    main()
