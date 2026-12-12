"""Offline bilingual source, checksum and PDF checks for the review copy."""
from __future__ import annotations

import argparse
import hashlib
import os
import re
import shutil
import subprocess
import unicodedata
import zipfile
from collections import Counter
from pathlib import Path

ROOT = Path(__file__).resolve().parent
LANGUAGES = ("en", "zh")
CHAPTERS = (
    "introduction", "setting", "domain", "neutral", "line", "scheme",
    "photon-norm", "photon", "position", "exterior", "timelike", "limit",
    "conclusion",
)
JOBS = tuple(f"{kind}-{lang}" for kind in ("paper", "significance") for lang in LANGUAGES)
SOURCES = (
    "README.md", "NOTICE.md", "PRIOR.md", "MAP.md", "build.sh", "check.py",
    "style.tex", "article.tex", "reference.tex",
    *(f"{job}.tex" for job in JOBS),
    *(f"{lang}/{chapter}.tex" for lang in LANGUAGES
      for chapter in CHAPTERS + ("significance",)),
)
PDFS = tuple(f"output/pdf/{job}.pdf" for job in JOBS)
BUNDLE = (*SOURCES, *PDFS, "output/pdf/SHA256SUMS")
DISPLAY = re.compile(
    r"\\begin\{((?:equation|align|gather|multline)\*?)\}(.*?)\\end\{\1\}", re.S
)
PATTERNS = {
    "inline": r"(?<!\\)\$([^$\n]+?)(?<!\\)\$",
    "tag": r"\\tag\{([^}]+)\}",
    "mention": r"\(([A-Z]\d{1,2})\)",
    "label": r"\\label\{([^}]+)\}",
    "reference": r"\\(?:eqref\{|ref\{|hyperref\[)([^}\]]+)",
    "citation": r"\\cite(?:\[[^\]]*\])?\{([^}]+)\}",
    "entry": r"\\bibitem\{([^}]+)\}",
}
MARKER = re.compile(r"\\(begin|end)\{([^}]+)\}")
PRIVATE = re.compile(
    r"(?:file:/|(?:/Users|/home|/private/var)/[^\s/]+/|[A-Za-z]:\\Users\\|"
    r"[A-Z0-9._%+-]+@[A-Z0-9.-]+\.[A-Z]{2,}|(?<!\w)t1[0-9][a-z0-9](?!\w))",
    re.I,
)
LOG_ERRORS = re.compile(
    r"^!|LaTeX Error:|Missing character:|Overfull \\[hv]box|"
    r"undefined (?:references|citations)|multiply defined|"
    r"Warning: (?:Citation|Reference) .+ undefined|destination with the same identifier|"
    r"has been referenced but does not exist|LaTeX Font Warning:|Internal error:",
    re.M,
)


def require(condition: bool, message: str) -> None:
    if not condition:
        raise ValueError(message)


def local(name: str) -> Path:
    p = ROOT / name
    require(p.is_file() and p.resolve() == p, f"Missing file or symlink: {name}")
    return p


def digest(name: str) -> str:
    return hashlib.sha256(local(name).read_bytes()).hexdigest()


def verify_list(name: str, expected: tuple[str, ...], prefix: str = "") -> None:
    records = local(name).read_text(encoding="utf-8").splitlines()
    require(len(records) == len(expected), f"Unexpected record count in {name}")
    seen = set()
    for record in records:
        value, filename = record.split("  ", 1)
        key = prefix + filename
        require(key in expected and key not in seen, f"Unexpected name in {name}: {key}")
        require(digest(key) == value, f"Checksum mismatch: {key}")
        seen.add(key)
    require(seen == set(expected), f"Incomplete list: {name}")


def read(name: str) -> str:
    return local(name).read_text(encoding="utf-8")


def collect(source: str, what: str) -> list[str]:
    return re.findall(PATTERNS[what], source)


def document(lang: str, note: bool) -> str:
    if note:
        return read(f"{lang}/significance.tex")
    return "\n".join([*(read(f"{lang}/{c}.tex") for c in CHAPTERS), read("reference.tex")])


def check_source() -> set[str]:
    chapters = tuple(re.findall(r"\\input\{\\LanguagePath/([^}]+)\}", read("article.tex")))
    require(chapters == CHAPTERS, "Unexpected order of chapters")
    for filename in SOURCES:
        source = read(filename)
        if filename.endswith((".tex", ".md")):
            require(not PRIVATE.search(source), f"Private marker in {filename}")
        if filename.endswith(".md"):
            for href in re.findall(r"\]\(([^)\s]+)\)", source):
                if not href.startswith(("https://", "#")):
                    target = href.split("#", 1)[0]
                    require(target in (*BUNDLE, "SHA256SUMS"), f"Unknown link in {filename}: {href}")
    for job in JOBS:
        src = read(f"{job}.tex")
        require(r"\def\LanguagePath{" + job[-2:] + "}" in src, f"Wrong input language for {job}")
        require((r"\def\ChinesePaper" in src) == job.endswith("-zh"), f"Wrong font mode for {job}")
        require((r"\def\ShortNote" in src) == job.startswith("significance-"), f"Wrong document type for {job}")
    counts = Counter()
    for chapter in CHAPTERS + ("significance",):
        a, b = (read(f"{lang}/{chapter}.tex") for lang in LANGUAGES)
        require(MARKER.findall(a) == MARKER.findall(b), f"Environment mismatch: {chapter}")
        stack = []
        for verb, name in MARKER.findall(a):
            if verb == "begin":
                stack.append(name)
            else:
                require(bool(stack) and stack.pop() == name, f"Unbalanced environment: {chapter}")
        require(not stack, f"Open environment: {chapter}")
        displays_a = DISPLAY.findall(a)
        displays_b = DISPLAY.findall(b)
        require(displays_a == displays_b, f"Display mismatch: {chapter}")
        counts["display"] += len(displays_a)
        require(len(a.splitlines()) == len(b.splitlines()), f"Parallel source length: {chapter}")
        for i, (left, right) in enumerate(zip(a.splitlines(), b.splitlines()), 1):
            for key in PATTERNS:
                left_items, right_items = collect(left, key), collect(right, key)
                counts[key] += len(left_items)
                require(Counter(left_items) == Counter(right_items),
                        f"{chapter}:{i} differs in {key}")
    tags = set()
    for note in (False, True):
        for lang in LANGUAGES:
            src = document(lang, note)
            title = f"{lang}, note={note}"
            labels = collect(src, "label")
            require(len(labels) == len(set(labels)), f"Duplicate label in {title}")
            require(set(collect(src, "reference")) <= set(labels), f"Broken reference in {title}")
            entries = collect(src, "entry")
            cites = {k.strip() for group in collect(src, "citation") for k in group.split(",")}
            require(len(entries) == len(set(entries)), f"Duplicate bibliography entry in {title}")
            require(cites == set(entries), f"Citations in {title}: {cites ^ set(entries)}")
            numbers = collect(src, "tag")
            require(len(numbers) == len(set(numbers)), f"Duplicate equation tag in {title}")
            tags.update(numbers)
            require(set(collect(src, "mention")) <= tags, f"Unknown equation tag in {title}")
    print("Matched per language:", ", ".join(f"{k}={counts[k]}" for k in
          ("inline", "display", "label", "reference", "tag", "citation")))
    return tags


def command(*args: str) -> str:
    env = {**os.environ, "LC_ALL": "C"}
    result = subprocess.run(args, check=True, text=True, capture_output=True,
                            encoding="utf-8", env=env)
    require(not result.stderr.strip(), f"{args[0]} diagnostic: {result.stderr}")
    return result.stdout


def check_pdf(tags: set[str], logs: bool) -> None:
    for name in ("pdfinfo", "pdftotext", "pdffonts"):
        require(shutil.which(name) is not None, f"Install Poppler to run {name}")
    urls = {}
    labels = {}
    for job, filename in zip(JOBS, PDFS):
        path = str(local(filename))
        info = command("pdfinfo", path)
        fields = dict(re.findall(r"^([A-Za-z]+):[ \t]*(.*)$", info, re.M))
        require(not fields.get("Author") and fields.get("Title"), f"Check title and author: {job}")
        require(fields.get("Creator") == "LaTeX", f"Unexpected creator: {job}")
        raw = command("pdftotext", "-layout", path, "-")
        visible = unicodedata.normalize("NFKC", raw)
        require("??" not in visible and "\ufffd" not in visible, f"Unresolved text: {job}")
        require("BRST" in visible and "QED" in visible and "a722fedb" in visible, f"Missing terms: {job}")
        pages = int(fields["Pages"])
        page_data = raw.rstrip("\n\f").split("\f")
        require(len(page_data) == pages and all(p.strip() for p in page_data), f"Blank page: {job}")
        links = command("pdfinfo", "-url", path)
        require(not PRIVATE.search(info + links + visible), f"Private marker: {job}")
        targets = {row.split(None, 2)[-1] for row in links.splitlines()[1:] if row.strip()}
        trusted = ("https://doi.org/", "https://arxiv.org/abs/", "https://www.numdam.org/item/")
        require(targets and all(s.startswith(trusted) for s in targets), f"Unexpected PDF link: {job}")
        urls[job] = targets
        fonts = command("pdffonts", path).splitlines()[2:]
        require(fonts and all(row.split()[-5] == "yes" for row in fonts), f"Non-embedded font: {job}")
        if job.startswith("paper"):
            found = set(collect(visible, "mention"))
            require(found == tags, f"Missing or extra equation tags in {job}: {found ^ tags}")
        if logs:
            log = read(f".aux/{job}.log")
            require("Output written on" in log and not LOG_ERRORS.search(log), f"Check log for {job}")
            require(local(f".aux/{job}.pdf").read_bytes() == Path(path).read_bytes(),
                    f"Archived PDF differs from current build: {job}")
            if job.startswith("paper"):
                aux = read(f".aux/{job}.aux")
                pairs = re.findall(r"^\\newlabel\{([^}]+)\}\{\{(.*?)\}\{\d+\}", aux, re.M)
                labels[job] = dict(pairs)
                symbols = set(collect(document(job[-2:], False), "label"))
                require(set(labels[job]) == symbols, f"Lost label in {job}")
                for tag in tags:
                    require(labels[job].get("eq:" + tag, "").strip("{}") == tag,
                            f"Equation number differs from its tag in {job}: {tag}")
        print(f"{job}: {pages} pages, {len(fonts)} embedded fonts, {len(targets)} distinct source links")
    if logs:
        require(labels["paper-en"] == labels["paper-zh"], "Numbering differs between languages")
        print(f"All {len(labels['paper-en'])} cross-reference numbers agree across the two builds")
    for k in ("paper", "significance"):
        require(urls[f"{k}-en"] == urls[f"{k}-zh"], f"Source links differ in {k}")


def check_destinations() -> None:
    try:
        from pypdf import PdfReader
    except ImportError as exc:
        raise ValueError("Install pypdf for --links") from exc
    for filename in PDFS:
        reader = PdfReader(local(filename), strict=True)
        destinations = reader.named_destinations
        require(not reader.attachments, f"Embedded files in {filename}")
        for key, dest in destinations.items():
            page = reader.get_destination_page_number(dest)
            require(page is not None and 0 <= page < len(reader.pages),
                    f"Missing destination page: {key} in {filename}")
        links = 0
        for i, page in enumerate(reader.pages, 1):
            for reference in page.get("/Annots", ()):
                item = reference.get_object()
                action = item.get("/A", {})
                if hasattr(action, "get_object"):
                    action = action.get_object()
                target = item.get("/Dest") or action.get("/D")
                if target is not None:
                    require(str(target) in destinations, f"Broken destination on page {i} of {filename}")
                    links += 1
                else:
                    require(action.get("/S") == "/URI" and action.get("/URI", "").startswith("https://"),
                            f"Unexpected annotation on page {i} of {filename}")
        print(f"{filename}: {links} internal links resolved, {len(destinations)} named destinations")


def archive(path: Path) -> None:
    """Write only the reviewed files. Fixed metadata keeps host details out."""
    names = {f"asymptotic-scattering/{name}": name for name in sorted((*BUNDLE, "SHA256SUMS"))}
    with zipfile.ZipFile(path, "x") as zf:
        for entry, name in names.items():
            info = zipfile.ZipInfo(entry, date_time=(2026, 12, 12, 0, 0, 0))
            info.create_system = 3
            info.external_attr = 0o100644 << 16
            zf.writestr(info, local(name).read_bytes(), compress_type=zipfile.ZIP_STORED)
    with zipfile.ZipFile(path) as zf:
        require(zf.namelist() == list(names), "Unexpected ZIP entries")
        for entry, name in names.items():
            require(zf.read(entry) == local(name).read_bytes(), f"Archive differs: {name}")
    print(f"Verified {len(names)} ZIP entries, SHA-256 {hashlib.sha256(path.read_bytes()).hexdigest()}")


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__)
    parser.add_argument("--links", action="store_true", help="verify internal PDF destinations with pypdf")
    parser.add_argument("--pdf", action="store_true", help="also examine PDFs using Poppler")
    parser.add_argument("--logs", action="store_true", help="compare PDFs and local build logs")
    parser.add_argument("--rebuilt", action="store_true", help="check a rebuild without comparing original hashes")
    parser.add_argument("--export", type=Path, help="copy the verified files to a new directory")
    parser.add_argument("--archive", type=Path, help="create a new standalone review ZIP")
    args = parser.parse_args()
    if (args.export or args.archive) and args.rebuilt:
        parser.error("An export requires the archived checksums")
    if not args.rebuilt:
        verify_list("SHA256SUMS", BUNDLE)
        verify_list("output/pdf/SHA256SUMS", PDFS, "output/pdf/")
        print(f"SHA-256 verified for {len(BUNDLE)} files")
    tags = check_source()
    if args.pdf or args.logs:
        check_pdf(tags, args.logs)
    if args.links:
        check_destinations()
    if args.export:
        dest = args.export.resolve()
        dest.mkdir(parents=True, exist_ok=False)
        for name in (*BUNDLE, "SHA256SUMS"):
            output = dest / name
            output.parent.mkdir(parents=True, exist_ok=True)
            shutil.copyfile(local(name), output)
            require(hashlib.sha256(output.read_bytes()).hexdigest() == digest(name), f"Export failed: {name}")
        print(f"Copied {len(BUNDLE) + 1} verified files into a new directory")
    if args.archive:
        archive(args.archive)
    print("These are document checks. They do not certify any mathematical assertion.")


if __name__ == "__main__":
    main()
