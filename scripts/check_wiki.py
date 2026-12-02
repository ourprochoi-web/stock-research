#!/usr/bin/env python3
"""wiki/ 비정본 린트. 경고만 한다. 기본 exit 0, --strict 일 때만 exit 1.

AGENTS.md §10: wiki 는 정본이 아니다. 이 스크립트는 파일을 고치지 않는다.
검사:
  · wiki/index.md 누락 페이지 · 유령 링크
  · related: 의 entity:KEY · page#T 가 brain/entities.json · brain/theses.json 에 있는지
  · related 줄(또는 frontmatter related)이 없는 페이지
  · 8KB 초과 콘텐츠 페이지의 상단 「## 현재 그림」(35줄 초과)
  · frontmatter 가 있을 때 aliases 중복 · name 과 첫 H1 불일치
  · 사실 표의 날짜 · 출처 · 등급 누락(건수와 샘플)
"""
from __future__ import annotations

import argparse
import json
import re
import sys
from collections import defaultdict
from pathlib import Path

SIZE_LIMIT = 8 * 1024
SNAPSHOT_LIMIT = 35
SNAPSHOT_HEAD = "## 현재 그림"
SKIP_NAMES = {"README.md", "index.md"}
SAMPLE_FACT = 5
SAMPLE_POINTER = 12

ENTITY_RE = re.compile(r"entity:([A-Za-z0-9][A-Za-z0-9._-]*)")
PAGE_REF_RE = re.compile(
    r"(?P<path>[A-Za-z0-9_./-]*)#T(?P<t>\d+)(?P<more>(?:\s*[·,]\s*T?\d+)*)"
)
MD_LINK_RE = re.compile(r"\]\(([^)\s]+)\)")
GRADE_RE = re.compile(r"ASR|[ABC①②③④]", re.IGNORECASE)
DATE_RE = re.compile(r"(?:19|20)\d{2}|날짜\s*미상|일자\s*미상")
H1_RE = re.compile(r"^#\s+(.+?)\s*$")
SEP_CELL_RE = re.compile(r"^:?-{3,}:?$")
EMPTY_MARKS = {"", "-", "—", "–", "―", "?", "n/a", "N/A", "없음"}


def repo_root(explicit: str | None) -> Path:
    if explicit:
        return Path(explicit).resolve()
    return Path(__file__).resolve().parents[1]


def load_json(path: Path):
    with path.open(encoding="utf-8") as f:
        return json.load(f)


def rel_wiki(wiki: Path, path: Path) -> str:
    return path.relative_to(wiki).as_posix()


def split_cells(line: str) -> list[str]:
    return [c.strip() for c in line.strip().strip("|").split("|")]


def is_separator(cells: list[str]) -> bool:
    if not cells:
        return False
    return all(SEP_CELL_RE.match(c.replace(" ", "")) for c in cells if c != "") and any(cells)


def looks_like_header(cells: list[str]) -> bool:
    labels = 0
    for c in cells:
        t = c.strip()
        if t.startswith("날짜") or t.startswith("출처") or t.startswith("등급"):
            labels += 1
    return labels >= 2


def header_index(cells: list[str]) -> dict[str, int]:
    found = {}
    for i, c in enumerate(cells):
        t = c.strip()
        if "date" not in found and t.startswith("날짜"):
            found["date"] = i
        elif "source" not in found and t.startswith("출처"):
            found["source"] = i
        elif "grade" not in found and t.startswith("등급"):
            found["grade"] = i
    return found


def cell_at(cells: list[str], idx: int | None) -> str:
    if idx is None or idx >= len(cells):
        return ""
    return cells[idx].strip()


def parse_frontmatter(text: str):
    """최소 YAML. `---` 블록이 없으면 (None, text)."""
    if not text.startswith("---\n") and not text.startswith("---\r\n"):
        return None, text
    newline = "\r\n" if text.startswith("---\r\n") else "\n"
    end = text.find(newline + "---", 3)
    if end < 0:
        return None, text
    raw = text[text.find(newline) + len(newline) : end]
    rest = text[end + len(newline) + 3 :]
    if rest.startswith(newline):
        rest = rest[len(newline) :]
    data: dict = {}
    current = None
    for line in raw.splitlines():
        if not line.strip() or line.strip().startswith("#"):
            continue
        if line[:1] in " \t":
            item = line.strip()
            if item.startswith("- "):
                item = item[2:].strip().strip("'\"")
                bucket = data.setdefault(current, [])
                if not isinstance(bucket, list):
                    data[current] = [bucket]
                    bucket = data[current]
                bucket.append(item)
            continue
        if ":" not in line:
            continue
        key, value = line.split(":", 1)
        current = key.strip()
        value = value.strip()
        if value in {"", "|", ">"}:
            data[current] = []
        elif value.startswith("[") and value.endswith("]"):
            inner = value[1:-1]
            data[current] = [
                part.strip().strip("'\"") for part in inner.split(",") if part.strip()
            ]
        else:
            data[current] = value.strip("'\"")
    return data, rest


def as_list(value) -> list[str]:
    if value is None:
        return []
    if isinstance(value, list):
        return [str(v).strip() for v in value if str(v).strip()]
    text = str(value).strip()
    if not text:
        return []
    if text.startswith("[") and text.endswith("]"):
        text = text[1:-1]
    return [part.strip().strip("'\"") for part in text.split(",") if part.strip()]


def first_h1(text: str) -> str:
    for line in text.splitlines():
        m = H1_RE.match(line)
        if m:
            return re.sub(r"\s+", " ", m.group(1)).strip()
    return ""


def related_chunks(text: str, front) -> list[str]:
    chunks = []
    for line in text.splitlines():
        if line.startswith("related:"):
            chunks.append(line[len("related:") :].strip())
    if front and "related" in front:
        value = front["related"]
        if isinstance(value, list):
            chunks.extend(str(v) for v in value)
        elif value:
            chunks.append(str(value))
    return chunks


def has_related(text: str, front) -> bool:
    if any(line.startswith("related:") for line in text.splitlines()):
        return True
    if not front or "related" not in front:
        return False
    value = front["related"]
    if isinstance(value, list):
        return any(str(v).strip() for v in value)
    return bool(str(value).strip())


def resolve_page(token: str, pages: dict):
    token = token.strip(" .")
    if not token:
        return None
    if token in pages:
        return token
    with_html = token if token.endswith(".html") else token + ".html"
    if with_html in pages:
        return with_html
    stem = token.split("/")[-1]
    if stem.endswith(".html"):
        stem = stem[: -len(".html")]
    hits = [key for key in pages if Path(key).stem == stem]
    if len(hits) == 1:
        return hits[0]
    if len(hits) > 1:
        return ("ambiguous", hits)
    return None


def thesis_ids(page: dict) -> set[str]:
    return {t.get("id") for t in page.get("theses") or [] if t.get("id")}


def check_pointers(rel: str, chunks: list[str], companies: dict, pages: dict, warnings: list):
    last_page = None
    for chunk in chunks:
        for key in ENTITY_RE.findall(chunk):
            if key not in companies:
                warnings.append(("related-pointer", f"{rel}: entity:{key} 가 entities.companies 에 없음"))
        for match in PAGE_REF_RE.finditer(chunk):
            path = match.group("path") or ""
            nums = [match.group("t")]
            nums.extend(re.findall(r"\d+", match.group("more") or ""))
            if path:
                resolved = resolve_page(path, pages)
            else:
                resolved = last_page
            if isinstance(resolved, tuple):
                shown = ", ".join(resolved[1][:3])
                warnings.append(("related-pointer", f"{rel}: {path} 가 여러 테제 페이지와 겹침 ({shown})"))
                last_page = None
                continue
            if not resolved:
                label = f"{path}#T{nums[0]}" if path else f"#T{nums[0]}"
                warnings.append(("related-pointer", f"{rel}: {label} 에 해당하는 theses 페이지가 없음"))
                if path:
                    last_page = None
                continue
            last_page = resolved
            ids = thesis_ids(pages[resolved])
            for num in nums:
                tid = f"T{num}"
                if tid not in ids:
                    warnings.append(("related-pointer", f"{rel}: {resolved}#{tid} 테제가 없음"))


def check_related_files(page: Path, wiki: Path, chunks: list[str], warnings: list):
    rel = rel_wiki(wiki, page)
    for chunk in chunks:
        for target in MD_LINK_RE.findall(chunk):
            href = target.split("#", 1)[0].strip()
            if not href.endswith(".md") or href.startswith(("http://", "https://")):
                continue
            dest = (page.parent / href).resolve()
            try:
                dest.relative_to(wiki.resolve())
            except ValueError:
                warnings.append(("related-pointer", f"{rel}: related 링크가 wiki 밖 ({href})"))
                continue
            if not dest.is_file():
                warnings.append(("related-pointer", f"{rel}: related 링크 파일 없음 ({href})"))


def snapshot_span(lines: list[str], start: int) -> list[str]:
    """`## 현재 그림`부터 사실 표·다음 제목 직전까지.

    첫 문장 뒤에 오는 불릿·CONFLICT·대체만 블록으로 센다.
    그 뒤의 기존 소개 문단(비정본 고지 등)은 블록에 넣지 않는다.
    """
    block = [lines[start]]
    seen_body = False
    for line in lines[start + 1 :]:
        stripped = line.strip()
        if re.match(r"^#{1,6}\s", line) or stripped == "---":
            break
        if stripped.startswith("| 날짜") or stripped.startswith("|날짜") or stripped.startswith(">"):
            break
        if stripped == "":
            block.append(line)
            continue
        continued = stripped.startswith(("-", "CONFLICT:", "대체:", "대체 "))
        if seen_body and not continued:
            break
        block.append(line)
        seen_body = True
    while block and not block[-1].strip():
        block.pop()
    return block


def check_snapshot(rel: str, path: Path, lines: list[str], warnings: list):
    if path.stat().st_size <= SIZE_LIMIT:
        return
    indexes = [i for i, line in enumerate(lines) if line.strip() == SNAPSHOT_HEAD]
    if not indexes:
        warnings.append(("snapshot", f"{rel}: {path.stat().st_size}B · 상단 {SNAPSHOT_HEAD} 없음"))
        return
    start = indexes[0]
    first_table = next((i for i, line in enumerate(lines) if line.strip().startswith("| 날짜") or line.strip().startswith("|날짜")), None)
    if start > 40 or (first_table is not None and start > first_table):
        warnings.append(("snapshot", f"{rel}: {SNAPSHOT_HEAD} 가 상단이 아님 (줄 {start + 1})"))
    block = snapshot_span(lines, start)
    if len(block) > SNAPSHOT_LIMIT:
        warnings.append(("snapshot", f"{rel}: {SNAPSHOT_HEAD} {len(block)}줄 (상한 {SNAPSHOT_LIMIT})"))


def check_frontmatter(rel: str, front, body: str, warnings: list):
    if front is None:
        return
    name = front.get("name")
    title = first_h1(body if front is not None else "")
    # body 는 frontmatter 를 떼기 전 전체일 수 있다. 호출부에서 본문을 넘긴다.
    if not isinstance(name, str) or not name.strip():
        warnings.append(("frontmatter", f"{rel}: frontmatter name 없음"))
    else:
        got = re.sub(r"\s+", " ", name).strip()
        if not title:
            warnings.append(("frontmatter", f"{rel}: name 「{got}」 · 첫 H1 없음"))
        elif got != title:
            warnings.append(("frontmatter", f"{rel}: name 「{got}」 ≠ H1 「{title}」"))
    aliases = as_list(front.get("aliases"))
    seen = {}
    for alias in aliases:
        key = alias.casefold()
        if key in seen:
            warnings.append(("frontmatter", f"{rel}: aliases 중복 「{alias}」 (앞: 「{seen[key]}」)"))
        else:
            seen[key] = alias


def check_fact_table(rel: str, lines: list[str], warnings: list):
    colmap = None
    for lineno, line in enumerate(lines, 1):
        if not line.startswith("|"):
            if line.strip():
                colmap = None
            continue
        cells = split_cells(line)
        if is_separator(cells):
            continue
        if looks_like_header(cells):
            colmap = header_index(cells)
            continue
        if not colmap:
            continue
        if not any(k in colmap for k in ("date", "source", "grade")):
            continue
        date = cell_at(cells, colmap.get("date"))
        source = cell_at(cells, colmap.get("source"))
        grade = cell_at(cells, colmap.get("grade"))
        where = f"{rel}:{lineno}"
        if "date" in colmap and not DATE_RE.search(date):
            warnings.append(("fact-date", f"{where} 날짜 없음 「{date[:60]}」"))
        if "source" in colmap and source.strip() in EMPTY_MARKS:
            warnings.append(("fact-source", f"{where} 출처 없음"))
        if "grade" in colmap and not GRADE_RE.search(grade):
            warnings.append(("fact-grade", f"{where} 등급 없음 「{grade[:40]}」"))


def index_targets(index_text: str) -> list[str]:
    targets = []
    for href in MD_LINK_RE.findall(index_text):
        path = href.split("#", 1)[0].strip()
        if path.endswith(".md") and not path.startswith(("http://", "https://")):
            targets.append(path)
    return targets


def collect(root: Path) -> list[tuple[str, str]]:
    wiki = root / "wiki"
    warnings: list[tuple[str, str]] = []
    entities = load_json(root / "brain" / "entities.json")
    theses = load_json(root / "brain" / "theses.json")
    companies = entities.get("companies") or {}
    pages = theses.get("pages") or {}

    index_path = wiki / "index.md"
    index_text = index_path.read_text(encoding="utf-8") if index_path.is_file() else ""
    if not index_path.is_file():
        warnings.append(("index-missing", "wiki/index.md 파일 없음"))

    content = sorted(
        p for p in wiki.rglob("*.md") if p.name not in SKIP_NAMES and p.is_file()
    )
    for path in content:
        rel = rel_wiki(wiki, path)
        if rel not in index_text:
            warnings.append(("index-missing", rel))

    wiki_resolved = wiki.resolve()
    for href in index_targets(index_text):
        dest = (wiki / href).resolve()
        try:
            dest.relative_to(wiki_resolved)
        except ValueError:
            warnings.append(("ghost", f"index 링크가 wiki 밖 ({href})"))
            continue
        if not dest.is_file():
            warnings.append(("ghost", href))

    for path in content:
        rel = rel_wiki(wiki, path)
        text = path.read_text(encoding="utf-8")
        front, _body = parse_frontmatter(text)
        lines = text.splitlines()
        if not has_related(text, front):
            warnings.append(("related-absent", rel))
        chunks = related_chunks(text, front)
        check_pointers(rel, chunks, companies, pages, warnings)
        check_related_files(path, wiki, chunks, warnings)
        check_snapshot(rel, path, lines, warnings)
        check_frontmatter(rel, front, text, warnings)
        check_fact_table(rel, lines, warnings)
    return warnings


def emit(warnings: list[tuple[str, str]], page_n: int) -> str:
    by = defaultdict(list)
    for kind, msg in warnings:
        by[kind].append(msg)
    lines = [f"[wiki] 콘텐츠 페이지 {page_n} · 경고 {len(warnings)} (비차단, --strict 만 exit 1)"]

    def section(title: str, kind: str, limit: int | None):
        rows = by.get(kind, [])
        lines.append(f"[wiki] {title} {len(rows)}")
        show = rows if limit is None else rows[:limit]
        for row in show:
            lines.append(f"    · {row}")
        if limit is not None and len(rows) > limit:
            lines.append(f"    · … 외 {len(rows) - limit}건")

    section("index 누락", "index-missing", None)
    section("유령 링크", "ghost", None)
    section("related 없음", "related-absent", None)
    section("related 포인터", "related-pointer", SAMPLE_POINTER)
    section("현재 그림", "snapshot", None)
    section("frontmatter", "frontmatter", None)
    lines.append(
        "[wiki] 사실 줄 누락 — "
        f"날짜 {len(by.get('fact-date', []))} · "
        f"출처 {len(by.get('fact-source', []))} · "
        f"등급 {len(by.get('fact-grade', []))}"
    )
    for kind in ("fact-date", "fact-source", "fact-grade"):
        for row in by.get(kind, [])[:SAMPLE_FACT]:
            lines.append(f"    · {row}")
        extra = len(by.get(kind, [])) - SAMPLE_FACT
        if extra > 0:
            lines.append(f"    · … {kind} 외 {extra}건")
    return "\n".join(lines)


def main(argv=None) -> int:
    parser = argparse.ArgumentParser(description="wiki 비정본 린트 (기본 exit 0)")
    parser.add_argument("--strict", action="store_true", help="경고가 하나라도 있으면 exit 1")
    parser.add_argument("--root", default=None, help="저장소 루트 (기본: 이 파일의 상위)")
    args = parser.parse_args(argv)
    root = repo_root(args.root)
    wiki = root / "wiki"
    page_n = len([p for p in wiki.rglob("*.md") if p.name not in SKIP_NAMES and p.is_file()])
    warnings = collect(root)
    print(emit(warnings, page_n))
    if args.strict and warnings:
        return 1
    return 0


if __name__ == "__main__":
    sys.exit(main())
