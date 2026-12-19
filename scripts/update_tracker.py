import os
import re

README_PATH = "README.md"
START_MARKER = "<!---LeetCode Topics Start-->"
END_MARKER = "<!---LeetCode Topics End-->"
REPO_BASE_URL = "https://github.com/AvijeetPaulKolkata/cpp-dsa-solutions-leetcode/tree/main"

DEFAULT_FALLBACK_TOPIC = "General"

PROBLEM_FOLDER_RE = re.compile(r"^\d{4}-[a-z0-9-]+$")
LINK_RE = re.compile(r"^\[([^\]]+)\]\(([^)]+)\)$")

DIFF_MAP = {
    "easy": "🟢 Easy",
    "medium": "🟡 Medium",
    "hard": "🔴 Hard",
}

PRIMARY_TOPIC_OVERRIDES = {
    "0242-valid-anagram": "Hash Table",
}


def parse_sections(block: str):
    sections = []
    slug_location = {}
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
                if slug not in slug_location:
                    slug_location[slug] = (current_topic, row)

    if current_topic is not None:
        sections.append((current_topic, current_rows))

    return sections, slug_location


def extract_metadata(folder: str):
    diff = None
    topics = []
    complexity_notes = []

    readme_file = os.path.join(folder, "README.md")
    if os.path.isfile(readme_file):
        text = open(readme_file, "r", encoding="utf-8", errors="ignore").read()

        d_match = re.search(r"\b(Easy|Medium|Hard)\b", text, re.IGNORECASE)
        if d_match:
            diff = DIFF_MAP[d_match.group(1).lower()]

        t_block = re.search(
            r"(?:Topics|Related Topics)[\s\S]{0,800}", text, re.IGNORECASE
        )
        if t_block:
            block = t_block.group(0)
            found = re.findall(r"\[([A-Za-z0-9 &/-]+)\]", block)
            if not found:
                found = re.findall(r">([A-Za-z0-9 &/-]+)</(?:a|span|div)", block)
            if not found:
                found = [
                    x.strip(" -*`")
                    for x in re.findall(r"[-*]\s*([A-Za-z0-9 &/-]+)", block)
                ]
            topics = [t.strip() for t in found if t.strip()]

    for fname in sorted(os.listdir(folder)):
        if fname.endswith(".cpp"):
            code = open(os.path.join(folder, fname), "r", encoding="utf-8", errors="ignore").read()
            tc = re.search(r"(?:TC|Time(?:\s+Complexity)?)[:\s]+([^\n/]+)", code, re.IGNORECASE)
            sc = re.search(r"(?:SC|Space(?:\s+Complexity)?)[:\s]+([^\n/]+)", code, re.IGNORECASE)
            if tc:
                complexity_notes.append(f"TC: `{tc.group(1).strip()}`")
            if sc:
                complexity_notes.append(f"SC: `{sc.group(1).strip()}`")
            break

    notes = " · ".join(complexity_notes) if complexity_notes else None
    return diff, topics, notes


def main():
    with open(README_PATH, "r", encoding="utf-8") as f:
        content = f.read()

    if START_MARKER not in content or END_MARKER not in content:
        raise RuntimeError("LeetCode Topics markers not found in README.md")

    before, rest = content.split(START_MARKER, 1)
    old_block, after = rest.split(END_MARKER, 1)

    sections, slug_location = parse_sections(old_block)
    section_map = {topic: rows for topic, rows in sections}

    folders = sorted(
        d for d in os.listdir(".")
        if os.path.isdir(d) and PROBLEM_FOLDER_RE.match(d)
    )

    for slug in folders:
        diff, topics, notes = extract_metadata(slug)
        url = f"{REPO_BASE_URL}/{slug}/"

        if slug in slug_location:
            existing_topic, (old_url, old_diff, old_notes) = slug_location[slug]
            final_url = old_url or url
            final_diff = diff if diff else (old_diff if "Unknown" not in old_diff else "🟢 Easy")

            if notes and ("Synced via LeetHub" in old_notes or not old_notes):
                final_notes = notes
            else:
                final_notes = old_notes or (notes or "Solved via LeetHub-3.0")

            target_topic = existing_topic
            if existing_topic.lower() == "uncategorized":
                target_topic = (
                    PRIMARY_TOPIC_OVERRIDES.get(slug)
                    or (topics[0] if topics else DEFAULT_FALLBACK_TOPIC)
                )
                section_map[existing_topic].pop(slug, None)

            section_map.setdefault(target_topic, {})
            if target_topic not in dict(sections):
                sections.append((target_topic, section_map[target_topic]))
            section_map[target_topic][slug] = (final_url, final_diff, final_notes)
            continue

        target_topic = (
            PRIMARY_TOPIC_OVERRIDES.get(slug)
            or (topics[0] if topics else DEFAULT_FALLBACK_TOPIC)
        )
        final_diff = diff or "🟢 Easy"
        final_notes = notes or "Synced via LeetHub-3.0"

        section_map.setdefault(target_topic, {})
        if target_topic not in dict(sections):
            sections.append((target_topic, section_map[target_topic]))
        section_map[target_topic][slug] = (url, final_diff, final_notes)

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
