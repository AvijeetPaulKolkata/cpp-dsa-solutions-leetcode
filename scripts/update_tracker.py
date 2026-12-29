import os
import re

README_PATH = "README.md"
START_MARKER = "<!---LeetCode Topics Start-->"
END_MARKER = "<!---LeetCode Topics End-->"
REPO_BASE_URL = "https://github.com/AvijeetPaulKolkata/cpp-dsa-solutions-leetcode/tree/main"

DEFAULT_FALLBACK_TOPIC = "General"
FALLBACK_TOPIC_NAMES = {"general", "uncategorized", "unknown"}

PROBLEM_FOLDER_RE = re.compile(r"^\d{4}-[a-z0-9-]+$")
LINK_RE = re.compile(r"^\[([^\]]+)\]\(([^)]+)\)$")

DIFF_MAP = {
    "easy": "🟢 Easy",
    "medium": "🟡 Medium",
    "hard": "🔴 Hard",
}

TOPIC_ALIASES = {
    "hash table": "Hash Table",
    "hashing": "Hash Table",
    "string": "String",
    "strings": "String",
    "two pointers": "Two Pointers",
    "array": "Array",
    "arrays": "Array",
    "sorting": "Sorting",
    "binary search": "Binary Search",
    "sliding window": "Sliding Window",
    "stack": "Stack",
    "monotonic stack": "Stack",
    "queue": "Queue",
    "linked list": "Linked List",
    "tree": "Tree",
    "trees": "Tree",
    "graph": "Graph",
    "graphs": "Graph",
    "dynamic programming": "Dynamic Programming",
    "dp": "Dynamic Programming",
    "greedy": "Greedy",
    "math": "Math",
    "bit manipulation": "Bit Manipulation",
    "recursion": "Recursion",
    "heap": "Heap",
}

KEYWORD_TOPIC_RULES = [
    ("Hash Table", [r"\bunordered_map\b", r"\bunordered_set\b", r"\bfreq\b", r"\bcount\[26\]\b", r"\bhash\b"]),
    ("Stack", [r"\bstd::stack\b", r"\bstack\s*<", r"\bmonotonic\b"]),
    ("Two Pointers", [r"\bleft\b.*\bright\b", r"\bwhile\s*\(\s*l\s*<\s*r", r"\bswap\s*\("]),
    ("Binary Search", [r"\bmid\s*=", r"\blower_bound\b", r"\bupper_bound\b"]),
    ("Sliding Window", [r"\bwindow\b", r"\bshrink\b"]),
    ("Dynamic Programming", [r"\bdp\s*\[", r"\bmemo\b"]),
    ("String", [r"\bstd::string\b", r"\bstring\b", r"\banagram\b", r"\bpalindrome\b"]),
    ("Array", [r"\bvector\s*<", r"\bnums\b", r"%\s*nums\.size\(\)", r"%\s*n\b"]),
    ("Math", [r"\bgcd\b", r"\blcm\b", r"\bfactorial\b", r"\bprime\b"]),
]


def normalize_topic(name: str) -> str:
    cleaned = re.sub(r"\s+", " ", name).strip(" -*`.,:/")
    if not cleaned:
        return ""
    key = cleaned.lower()
    if key in TOPIC_ALIASES:
        return TOPIC_ALIASES[key]
    return cleaned.title()


def parse_sections(block: str):
    sections = []
    slug_locations = {}
    current_topic = None
    current_rows = {}

    for line in block.splitlines():
        stripped = line.strip()
        if stripped.startswith("### ") and stripped != "### Progress by Topic":
            if current_topic is not None:
                sections.append((current_topic, current_rows))
            current_topic = stripped[4:].strip()
            current_rows = {}
        elif current_topic is not None and stripped.startswith("|"):
            if "---" in stripped or re.search(r"\|\s*Problem\s*\|", stripped):
                continue
            parts = [p.strip() for p in stripped.strip("|").split("|")]
            if len(parts) >= 3:
                m = LINK_RE.match(parts[0])
                slug = m.group(1) if m else parts[0].strip("`")
                url = m.group(2) if m else f"{REPO_BASE_URL}/{slug}/"
                diff = parts[1]
                notes = " | ".join(parts[2:])
                row = (url, diff, notes)
                current_rows[slug] = row
                slug_locations.setdefault(slug, []).append((current_topic, row))

    if current_topic is not None:
        sections.append((current_topic, current_rows))

    return sections, slug_locations


def extract_topics_from_text(text: str):
    topics = []
    seen = set()

    def add_topic(raw: str):
        norm = normalize_topic(raw)
        if norm and norm.lower() not in {"topics", "related topics", "companies", "similar questions"} | FALLBACK_TOPIC_NAMES:
            if norm not in seen:
                seen.add(norm)
                topics.append(norm)

    for block in re.findall(r"(?:Topics|Related Topics)[\s\S]{0,1500}", text, re.IGNORECASE):
        plain = re.sub(r"<[^>]+>", " ", block)
        for m in re.findall(r"\[([A-Za-z0-9 &/-]+)\]", plain):
            add_topic(m)
        for line in plain.splitlines():
            line = line.strip(" -*•|")
            if re.match(r"^[A-Za-z][A-Za-z0-9 &/-]{1,35}$", line):
                add_topic(line)

    for line in text.splitlines():
        if re.search(r"\b(topic|topics|tag|tags)\b", line, re.IGNORECASE) and ":" in line:
            after = re.sub(r"<[^>]+>", " ", line.split(":", 1)[1])
            for part in re.split(r"[,;|/]", after):
                add_topic(part)

    return topics


def extract_revisit_note(text: str):
    match = re.search(r"(?:revisit|todo)[^\n\r;)]*", text, re.IGNORECASE)
    if not match:
        return None
    cleaned = re.sub(r"\s+", " ", match.group(0)).strip(" *`.,:-")
    if not cleaned:
        return None
    if cleaned.lower().startswith("revisit"):
        return f"({cleaned})"
    return f"(revisit; {cleaned})"


def extract_metadata(folder: str):
    diff = None
    topics = []
    complexity_notes = []
    revisit_notes = []
    cpp_texts = []

    for root, _, files in os.walk(folder):
        for fname in sorted(files):
            fpath = os.path.join(root, fname)
            lower = fname.lower()

            if lower.endswith(".md"):
                text = open(fpath, "r", encoding="utf-8", errors="ignore").read()
                if diff is None:
                    d_match = re.search(r"\b(Easy|Medium|Hard)\b", text, re.IGNORECASE)
                    if d_match:
                        diff = DIFF_MAP[d_match.group(1).lower()]
                for t in extract_topics_from_text(text):
                    if t not in topics:
                        topics.append(t)
                rev = extract_revisit_note(text)
                if rev and rev not in revisit_notes:
                    revisit_notes.append(rev)

            elif lower.endswith(".cpp"):
                cpp_texts.append(open(fpath, "r", encoding="utf-8", errors="ignore").read())

    cpp_code = "\n\n".join(cpp_texts)
    if cpp_code:
        tc = re.search(r"(?:TC|Time(?:\s+Complexity)?)[:\s]+([^\n/]+)", cpp_code, re.IGNORECASE)
        sc = re.search(r"(?:SC|Space(?:\s+Complexity)?)[:\s]+([^\n/]+)", cpp_code, re.IGNORECASE)
        if tc:
            complexity_notes.append(f"TC: `{tc.group(1).strip()}`")
        if sc:
            complexity_notes.append(f"SC: `{sc.group(1).strip()}`")

        rev = extract_revisit_note(cpp_code)
        if rev and rev not in revisit_notes:
            revisit_notes.append(rev)

        if not topics:
            inferred = []
            for topic_name, patterns in KEYWORD_TOPIC_RULES:
                if any(re.search(p, cpp_code, re.IGNORECASE) for p in patterns):
                    inferred.append(topic_name)
            topics = inferred[:2]

    if not topics:
        folder_lower = folder.lower()
        if "array" in folder_lower or "subarray" in folder_lower:
            topics = ["Array"]
        elif "string" in folder_lower or "palindrome" in folder_lower:
            topics = ["String"]

    parts = []
    if complexity_notes:
        parts.append(" · ".join(complexity_notes))
    if revisit_notes:
        parts.append(f"*{revisit_notes[0]}*")

    notes = " ".join(parts) if parts else None
    return diff, topics, notes


def merge_notes(old_notes: str, new_notes: str | None) -> str:
    old_clean = (old_notes or "").strip()
    new_clean = (new_notes or "").strip()

    old_rev = re.search(r"\*?\((?:revisit|todo)[^)\n]*\)\*?", old_clean, re.IGNORECASE)
    new_rev = re.search(r"\*?\((?:revisit|todo)[^)\n]*\)\*?", new_clean, re.IGNORECASE)

    rev_text = (new_rev or old_rev).group(0).strip("*") if (new_rev or old_rev) else None

    base_notes = old_clean
    if new_clean and ("Synced via LeetHub" in old_clean or not old_clean):
        base_notes = re.sub(r"\*?\((?:revisit|todo)[^)\n]*\)\*?", "", new_clean, flags=re.IGNORECASE).strip()
    elif new_clean and ("TC:" in new_clean or "SC:" in new_clean) and ("TC:" not in old_clean and "SC:" not in old_clean):
        new_tc_sc = re.sub(r"\*?\((?:revisit|todo)[^)\n]*\)\*?", "", new_clean, flags=re.IGNORECASE).strip()
        base_notes = f"{old_clean} · {new_tc_sc}".strip(" ·")

    if not base_notes:
        base_notes = "Synced via LeetHub-3.0"

    if rev_text and rev_text.lower() not in base_notes.lower():
        return f"{base_notes} *{rev_text}*"
    return base_notes


def ensure_section(sections, section_map, topic):
    if topic not in section_map:
        section_map[topic] = {}
        sections.append((topic, section_map[topic]))
    return section_map[topic]


def main():
    with open(README_PATH, "r", encoding="utf-8") as f:
        content = f.read()

    if START_MARKER not in content or END_MARKER not in content:
        raise RuntimeError("LeetCode Topics markers not found in README.md")

    before, rest = content.split(START_MARKER, 1)
    old_block, after = rest.split(END_MARKER, 1)

    sections, slug_locations = parse_sections(old_block)
    section_map = {topic: rows for topic, rows in sections}

    folders = sorted(
        d for d in os.listdir(".")
        if os.path.isdir(d) and PROBLEM_FOLDER_RE.match(d)
    )

    for slug in folders:
        diff, topics, notes = extract_metadata(slug)
        url = f"{REPO_BASE_URL}/{slug}/"

        if slug in slug_locations:
            existing_locs = slug_locations[slug]
            existing_topics = [t for t, _ in existing_locs]
            _, (_, old_diff, old_notes) = existing_locs[0]

            final_diff = diff if diff else (old_diff if "Unknown" not in old_diff else "🟢 Easy")
            final_notes = merge_notes(old_notes, notes)

            if topics:
                for t in existing_topics:
                    if t.lower() in FALLBACK_TOPIC_NAMES:
                        section_map.get(t, {}).pop(slug, None)
                kept_topics = [t for t in existing_topics if t.lower() not in FALLBACK_TOPIC_NAMES]
                target_topics = list(dict.fromkeys(kept_topics + topics))
            else:
                target_topics = existing_topics or [DEFAULT_FALLBACK_TOPIC]

            for topic in target_topics:
                rows = ensure_section(sections, section_map, topic)
                old_row_url = section_map.get(topic, {}).get(slug, (url,))[0]
                rows[slug] = (old_row_url or url, final_diff, final_notes)
            continue

        target_topics = topics or [DEFAULT_FALLBACK_TOPIC]
        final_diff = diff or "🟢 Easy"
        final_notes = notes or "Synced via LeetHub-3.0"

        for topic in target_topics:
            rows = ensure_section(sections, section_map, topic)
            rows[slug] = (url, final_diff, final_notes)

    sections = [(t, r) for t, r in sections if r]

    out_lines = ["", "### Progress by Topic", ""]
    for topic, rows in sections:
        out_lines.append(f"### {topic}")
        out_lines.append("")
        out_lines.append("| Problem | Difficulty | Notes |")
        out_lines.append("| :--- | :---: | :--- |")
        for slug, (url, diff, notes) in rows.items():
            out_lines.append(f"| [{slug}]({url}) | {diff} | {notes} |")
        out_lines.append("")

    new_block = "\n".join(out_lines).rstrip() + "\n"
    new_content = before + START_MARKER + new_block + END_MARKER + after

    if new_content != content:
        with open(README_PATH, "w", encoding="utf-8") as f:
            f.write(new_content)
        print("README.md synced.")
    else:
        print("No changes.")


if __name__ == "__main__":
    main()
