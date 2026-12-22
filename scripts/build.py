"""Build both Land sites in a fresh directory using the pinned shared tooling."""

import argparse
from html import escape
from pathlib import Path
import re
import shutil
import subprocess
import sys
from tempfile import TemporaryDirectory

from gitbook_spacing import FENCE, spacing_issues
import sync_to_mintlify as mintlify

ROOT = Path(__file__).resolve().parents[1]
CONTENT = ROOT / "content"
SETTINGS = ROOT / "publishing"
# Keep the existing GitBook section fragments independently of the folder names.
FRAGMENTS = {
    "Superintelligence": "superintelligence-and-land",
    "The problem and the response": "problems-with-current-land-arrangements",
    "Land tax systems and proposals": "real-world-land-tax-systems",
}


def summary(pages):
    lines = []
    remaining = set(pages)
    for line in (ROOT / "navigation.md").read_text().splitlines():
        entry = re.fullmatch(r"(\s*[*-]) \[(.+?)\]\(content/(.+\.md)\)", line)
        if entry:
            bullet, title, path = entry.groups()
            if path not in remaining:
                raise ValueError(f"Missing or duplicate page: {path}")
            remaining.remove(path)
            if f"# {title}" not in pages[path].splitlines():
                raise ValueError(f"Navigation title differs from {path}")
            target = "README.md" if path == "overview.md" else path
            line = f"{bullet[:-1]}* [{title}]({target})"
        elif line.startswith("## "):
            fragment = FRAGMENTS.get(line[3:])
            if fragment:
                line += f' <a href="#{fragment}" id="{fragment}"></a>'
        elif line and not line.startswith("# "):
            raise ValueError(f"Unexpected navigation line: {line}")
        lines.append(line)
    if remaining:
        raise ValueError(f"Pages missing from navigation: {sorted(remaining)}")
    return "\n".join(lines) + "\n"


def gitbook_page(path, text, pages, assets):
    # The shared checker already recognises headings and bold labels outside fences.
    lines = text.splitlines(keepends=True)
    for issue in reversed(spacing_issues(text)):
        if issue.warning:
            lines.insert(issue.line - 1, "<br>\n\n")
    text = "".join(lines)

    def link(match):
        image, label, target = match.groups()
        if target.startswith(("https://", "http://", "mailto:", "#")):
            return match[0]
        file, separator, anchor = target.partition("#")
        source = (CONTENT / path).parent
        dest = (source / file).resolve()
        if image:
            name = dest.relative_to(ROOT / "assets/images").as_posix()
            if not dest.is_file() or "/" in name:
                raise ValueError(f"Invalid image in {path}: {target}")
            assets.add(name)
            prefix = "../" * (len(Path(path).parts) - 1)
            return (f'<figure><img src="{prefix}.gitbook/assets/{name}" '
                    f'alt="{escape(label)}"><figcaption></figcaption></figure>')
        if dest.relative_to(CONTENT).as_posix() not in pages:
            raise ValueError(f"Broken link in {path}: {target}")
        if dest == CONTENT / "overview.md":
            return f'[{label}]({file.removesuffix("overview.md")}README.md{separator}{anchor})'
        return match[0]

    fence = ""
    result = []
    for line in text.splitlines(keepends=True):
        marker = FENCE.match(line)
        if marker:
            if not fence:
                fence = marker[1]
            elif marker[1].startswith(fence):
                fence = ""
        elif not fence:
            line = re.sub(r"(!?)\[([^\]]*)\]\(([^)]+)\)", link, line)
        result.append(line)
    return "".join(result)


def build(output):
    pages = {p.relative_to(CONTENT).as_posix(): p.read_text()
             for p in CONTENT.rglob("*.md")}
    with TemporaryDirectory() as temp:
        site = Path(temp).resolve()
        book = site / "land"
        book.mkdir()
        settings = SETTINGS / "gitbook"
        shutil.copy(settings / "gitbook-docs.yaml", site)
        shutil.copy(settings / ".gitbook.yaml", book)
        (book / "SUMMARY.md").write_text(summary(pages))
        assets = set()
        for path, text in pages.items():
            page = book / ("README.md" if path == "overview.md" else path)
            page.parent.mkdir(parents=True, exist_ok=True)
            page.write_text(gitbook_page(path, text, pages, assets))
        for name in assets:
            folder = book / ".gitbook/assets"
            folder.mkdir(parents=True, exist_ok=True)
            shutil.copy(ROOT / "assets/images" / name, folder)
        shutil.copytree(site, output / "gitbook")

        # Give the existing converter its usual combined checkout, then split outputs.
        shutil.copytree(SETTINGS / "mintlify", site, dirs_exist_ok=True)
        converter = mintlify.Converter(site, mintlify.identify_site(site))
        converter.sync(check=False)
        check = Path(mintlify.__file__).with_name("check.py")
        subprocess.run([sys.executable, check, site], check=True)
        for item in site.iterdir():
            if item == book or item.name == "gitbook-docs.yaml":
                continue
            target = output / "mintlify" / item.name
            target.parent.mkdir(parents=True, exist_ok=True)
            shutil.move(item, target)


if __name__ == "__main__":
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("output", type=Path, help="New directory for both exports")
    build(parser.parse_args().output)
