"""Create one note, lab or checklist and index it without replacing previous work."""
import argparse
import re
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
TRACKS = {"note": "foundations", "lab": "labs", "checklist": "checklists"}
MARKER = "\n\n<!-- end:index -->"


def create(root: Path, kind: str, slug: str, title: str) -> Path:
    if not re.fullmatch(r"[a-z0-9]+(?:-[a-z0-9]+)*", slug) or len(slug) > 90:
        raise ValueError("Use up to 90 lowercase letters, digits and separating hyphens.")
    if re.fullmatch(r"con|prn|aux|nul|com[0-9]|lpt[0-9]|readme", slug):
        raise ValueError("Choose a portable filename that is not reserved.")
    title = title.strip()
    if not title or not title.isprintable():
        raise ValueError("Supply a single line of text for the title.")
    label = re.sub(r"([\\|\[\]<>`*_])", r"\\\1", title)
    folder = root / TRACKS[kind]
    target = f"{slug}/README.md" if kind == "lab" else f"{slug}.md"
    page = folder / target
    index = folder / "README.md"
    original = index.read_text(encoding="utf-8")
    if original.count(MARKER) != 1:
        raise ValueError("Expected exactly one end:index marker in the collection.")
    if page.exists() or (kind == "lab" and page.parent.exists()) or f"]({target})" in original:
        raise FileExistsError(f"Entry or index row already exists for {slug}.")
    template = (root / "templates" / f"{kind}.md").read_text(encoding="utf-8")
    new_row = f"\n| [{label}]({target}) | Draft | Pending |"
    updated = original.replace(MARKER, new_row + MARKER)
    if kind == "lab":
        page.parent.mkdir()
    with page.open("x", encoding="utf-8", newline="\n") as stream:
        stream.write(template.replace("{{title}}", label))
    index.write_text(updated, encoding="utf-8", newline="\n")
    return page


def main():
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("kind", choices=TRACKS)
    parser.add_argument("slug", help="Lowercase name with hyphens")
    parser.add_argument("title", help="Entry title in quotes")
    args = parser.parse_args()
    try:
        page = create(ROOT, args.kind, args.slug, args.title)
    except (ValueError, OSError) as exc:
        parser.error(str(exc))
    print("Created", page.relative_to(ROOT).as_posix(), "and updated the collection index.")


if __name__ == "__main__":
    main()
