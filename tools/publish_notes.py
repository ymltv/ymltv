"""Publish scheduled notes: scheduled/YYYY-MM-DD-slug.md moves to notes/ on or after its date (UTC),
and the list in README.md between the markers is rebuilt, newest first. Run daily by GitHub Actions."""
import datetime, pathlib, re, shutil

root = pathlib.Path(__file__).resolve().parent.parent
today = datetime.datetime.utcnow().date().isoformat()
for f in sorted((root / "scheduled").glob("*.md")):
    if f.name[:10] <= today:
        shutil.move(str(f), root / "notes" / f.name)

items = []
for f in sorted((root / "notes").glob("*.md"), reverse=True):
    m = re.search(r"^# (.+)$", f.read_text(encoding="utf-8"), re.M)
    d = datetime.date.fromisoformat(f.name[:10]).strftime("%-d %b %Y")
    items.append(f"- **{d}** · [{m.group(1) if m else f.stem}](notes/{f.name})")

readme = root / "README.md"
t = readme.read_text(encoding="utf-8")
block = "\n".join(items) if items else "_First note on 12 December 2026._"
t = re.sub(r"(<!-- notes:start -->\n).*?(\n<!-- notes:end -->)", lambda m: m.group(1) + block + m.group(2), t, flags=re.S)
readme.write_text(t, encoding="utf-8")
