#!/usr/bin/env python3
"""Lint a call prep brief written in markdown.

Usage:
    python check_prep.py brief.md
    python check_prep.py brief.md --today 2026-12-08

Sections are matched by keyword (see references/source-log.md and SKILL.md):
who (Who they are), news (Recent news), priorit (Likely priorities), angle
(Our angle), question (Questions to ask), objection (Objections and answers),
outcome (Outcome we want), source (Sources).

Checks: every factual line has a source marker or URL, every source marker is
defined, every news item is dated, news older than 12 months is flagged, exactly
five questions, objections paired with answers, exactly one outcome, numbers in
the angle carry a source, and overall length.

Exit code is always 0. The report prints OK, WARN and FAIL lines and a score.
Score: OK counts 1, WARN counts 0.5, FAIL counts 0, divided by all checks.
"""
import argparse
import datetime as dt
import re

MARKER_RE = re.compile(r"\[S\d+\]")
URL_RE = re.compile(r"https?://\S+")
DATE_RE = re.compile(
    r"\b(\d{4})-(\d{2})(?:-(\d{2}))?\b"
    r"|\b(Jan|Feb|Mar|Apr|May|Jun|Jul|Aug|Sep|Oct|Nov|Dec)[a-z]*\.? (?:(\d{1,2}),? )?(\d{4})\b"
)
MONTHS = {m: i for i, m in enumerate(
    ["Jan", "Feb", "Mar", "Apr", "May", "Jun", "Jul", "Aug", "Sep", "Oct", "Nov", "Dec"], 1)}
GAP_RE = re.compile(r"(?i)^(no |not found|none|gap|could not|couldn't)")
ITEM_RE = re.compile(r"^\s*(?:\d+[.)]|[-*])\s+(.*)$")
MAX_WORDS = 600
MIN_WORDS = 150


class Report:
    def __init__(self):
        self.rows = []

    def add(self, status, msg):
        self.rows.append((status, msg))

    def score(self):
        total = len(self.rows)
        if not total:
            return 0
        ok = sum(1 for s, _ in self.rows if s == "OK")
        warn = sum(1 for s, _ in self.rows if s == "WARN")
        return round(100 * (ok + 0.5 * warn) / total)


def split_sections(text):
    title = ""
    sections = {}
    current = None
    for raw in text.splitlines():
        line = raw.rstrip()
        if line.startswith("# ") and not title:
            title = line[2:].strip()
        elif line.startswith("## "):
            current = line[3:].strip()
            sections[current] = []
        elif current is not None:
            sections[current].append(line)
    return title, sections


def find(sections, keyword):
    for key, lines in sections.items():
        if keyword in key.lower():
            return key, lines
    return None, None


def content_lines(lines):
    """Non-empty lines that are not sub-headings."""
    return [l.strip() for l in lines if l.strip() and not l.strip().startswith("#")]


def items(lines):
    """Bullet or numbered items, or prose lines when there are no bullets."""
    out = []
    for line in content_lines(lines):
        m = ITEM_RE.match(line)
        out.append(m.group(1).strip() if m else line)
    return out


def parse_date(text):
    m = DATE_RE.search(text)
    if not m:
        return None
    if m.group(1):
        year, month = int(m.group(1)), int(m.group(2))
        day = int(m.group(3)) if m.group(3) else 1
    else:
        month = MONTHS[m.group(4)]
        day = int(m.group(5)) if m.group(5) else 1
        year = int(m.group(6))
    try:
        return dt.date(year, month, day), m.group(0)
    except ValueError:
        return None


def check_sources(sections, r):
    _, src_lines = find(sections, "source")
    defined = set()
    if src_lines is not None:
        weak = []
        for line in content_lines(src_lines):
            m = re.match(r"^[-*]?\s*\[S(\d+)\]", line)
            if m:
                defined.add(f"[S{m.group(1)}]")
                if not URL_RE.search(line) and not DATE_RE.search(line):
                    weak.append(f"[S{m.group(1)}]")
        if weak:
            r.add("WARN", f"source(s) with no URL and no date: {', '.join(weak)}")
        if defined:
            r.add("OK", f"{len(defined)} sources listed")
        else:
            r.add("FAIL", "Sources section has no [S1]-style entries")
    else:
        r.add("FAIL", "no Sources section")
    return defined


def check_facts(sections, defined, r):
    unsourced, undefined = [], set()
    for keyword, label in (("who", "who they are"), ("news", "recent news"),
                           ("priorit", "likely priorities")):
        key, lines = find(sections, keyword)
        if lines is None:
            r.add("FAIL", f"no section for {label}")
            continue
        bad = []
        for line in items(lines):
            if GAP_RE.match(line):
                continue
            markers = MARKER_RE.findall(line)
            if not markers and not URL_RE.search(line):
                bad.append(line)
            for mk in markers:
                if defined and mk not in defined:
                    undefined.add(mk)
        if bad:
            unsourced += [f"{label}: {b[:50]}" for b in bad]
        else:
            r.add("OK", f"{label}: every factual line is sourced")
    if unsourced:
        r.add("FAIL", f"{len(unsourced)} factual line(s) without a source: " + " | ".join(unsourced[:3]))
    if undefined:
        r.add("FAIL", f"source marker(s) used but not in Sources: {', '.join(sorted(undefined))}")


def check_news(sections, today, r):
    _, lines = find(sections, "news")
    if lines is None:
        return
    gaps = [l for l in items(lines) if GAP_RE.match(l)]
    news = [l for l in items(lines) if not GAP_RE.match(l)]
    if not news:
        if gaps:
            r.add("OK", "news section states the gap instead of guessing")
        else:
            r.add("FAIL", "news section is empty; add dated items or state the gap")
        return
    undated = []
    for item in news:
        parsed = parse_date(item)
        if parsed is None:
            undated.append(item[:50])
            continue
        when, shown = parsed
        age = (today - when).days
        if age > 365:
            r.add("WARN", f"news older than 12 months ({shown}): {item[:60]}")
    if undated:
        r.add("FAIL", f"{len(undated)} news item(s) with no date: " + " | ".join(undated))
    else:
        r.add("OK", f"{len(news)} news item(s), all dated")


def check_questions(sections, r):
    _, lines = find(sections, "question")
    if lines is None:
        r.add("FAIL", "no Questions to ask section")
        return
    qs = [l for l in items(lines) if l]
    n = len(qs)
    if n == 5:
        r.add("OK", "exactly five questions")
    else:
        r.add("FAIL", f"{n} questions; the brief needs exactly five")
    no_q = [q[:50] for q in qs if not q.rstrip().endswith("?")]
    if no_q:
        r.add("WARN", f"{len(no_q)} question(s) do not end with a question mark: " + " | ".join(no_q[:2]))


def check_objections(sections, r):
    _, lines = find(sections, "objection")
    if lines is None:
        r.add("WARN", "no Objections and answers section")
        return
    text = "\n".join(content_lines(lines))
    pairs = len(re.findall(r"(?i)objection\s*:", text))
    answers = len(re.findall(r"(?i)answer\s*:", text))
    if pairs < 2:
        r.add("WARN", f"{pairs} objection(s); prepare two to four")
    if answers < pairs:
        r.add("FAIL", f"{pairs} objection(s) but {answers} answer(s); every objection needs an answer")
    elif pairs >= 2:
        r.add("OK", f"{pairs} objections, each with an answer")


def check_outcome(sections, full_text, r):
    _, lines = find(sections, "outcome")
    if lines is None:
        r.add("FAIL", "no Outcome we want section")
        return
    body = content_lines(lines)
    if len(body) == 0:
        r.add("FAIL", "outcome section is empty; state exactly one outcome")
        return
    if len(body) > 1:
        r.add("FAIL", f"{len(body)} lines in the outcome section; state exactly one")
        return
    sentences = [s for s in re.split(r"(?<=[.!?])\s+", body[0]) if s.strip()]
    bundled = len(re.findall(r",|\band\b", body[0]))
    if len(sentences) > 1:
        r.add("WARN", "outcome runs to more than one sentence; cut it to one")
    elif bundled >= 2:
        r.add("WARN", "outcome bundles several actions (commas or 'and'); pick the one that matters")
    else:
        r.add("OK", "exactly one stated outcome")
    labelled = re.findall(r"(?im)^[-*]?\s*(?:our )?outcome\s*:", full_text)
    if len(labelled) > 1:
        r.add("FAIL", f"{len(labelled)} 'Outcome:' lines in the brief; keep one")


def check_angle(sections, r):
    _, lines = find(sections, "angle")
    if lines is None:
        r.add("FAIL", "no Our angle section")
        return
    text = " ".join(content_lines(lines))
    if not text:
        r.add("FAIL", "Our angle section is empty")
        return
    bare = [w for w in re.findall(r"\d[\d.,%]*", text) if not MARKER_RE.search(text)]
    if bare:
        r.add("WARN", f"numbers in our angle with no source marker: {', '.join(bare[:3])}")
    else:
        r.add("OK", "our angle is present and any numbers are sourced")


def main():
    parser = argparse.ArgumentParser(description="Lint a call prep brief (markdown).")
    parser.add_argument("path", help="brief.md")
    parser.add_argument("--today", default=None, help="fixed date for news age, YYYY-MM-DD")
    args = parser.parse_args()
    r = Report()
    today = dt.date.today()
    if args.today:
        try:
            today = dt.date.fromisoformat(args.today)
        except ValueError:
            r.add("WARN", f"--today '{args.today}' is not YYYY-MM-DD; using the system date")
    try:
        with open(args.path, encoding="utf-8") as fh:
            text = fh.read()
    except OSError as exc:
        r.add("FAIL", f"could not read brief: {exc}")
        text = ""
    title, sections = split_sections(text)
    if title:
        r.add("OK", "title present")
    else:
        r.add("WARN", "no '# Call prep: company' title")
    if text:
        if re.search(r"(?i)\bgoal\b|\bmeeting\b", text.split("\n## ")[0]):
            r.add("OK", "meeting goal stated under the title")
        else:
            r.add("WARN", "no meeting goal under the title")
        for keyword, label in (("who", "Who they are"), ("priorit", "Likely priorities")):
            if find(sections, keyword)[1] is None:
                r.add("FAIL", f"missing section: {label}")
        defined = check_sources(sections, r)
        check_facts(sections, defined, r)
        check_news(sections, today, r)
        check_angle(sections, r)
        check_questions(sections, r)
        check_objections(sections, r)
        check_outcome(sections, text, r)
        body_words = 0
        for key, lines in sections.items():
            if "source" not in key.lower():
                body_words += len(" ".join(lines).split())
        if body_words > MAX_WORDS:
            r.add("WARN", f"{body_words} words; the brief should fit one page (about {MAX_WORDS} words)")
        elif body_words < MIN_WORDS:
            r.add("WARN", f"{body_words} words; thin for a call brief, check each section has content")
        else:
            r.add("OK", f"{body_words} words, within one page")
    for status, msg in r.rows:
        print(f"{status:<5} {msg}")
    ok = sum(1 for s, _ in r.rows if s == "OK")
    warn = sum(1 for s, _ in r.rows if s == "WARN")
    fail = sum(1 for s, _ in r.rows if s == "FAIL")
    print(f"\nScore: {r.score()}/100  (OK {ok}, WARN {warn}, FAIL {fail})  checked against {today.isoformat()}")


if __name__ == "__main__":
    main()
