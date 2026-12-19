import os
import re

README_PATH = "README.md"
START_MARKER = "<!---LeetCode Topics Start-->"
END_MARKER = "<!---LeetCode Topics End-->"
REPO_BASE_URL = "https://github.com/AvijeetPaulKolkata/cpp-dsa-solutions-leetcode/blob/main"

PROBLEM_FOLDER_RE = re.compile(r"^\d{4}-[a-z0-9-]+$")
LINK_RE = re.compile(r"^\[([^\]]+)\]\(([^)]+)\)$")


def parse_sections(block: str):
    """Returns ordered list of (topic, rows_dict) and a set of all seen problem slugs."""
    sections = []
    current_topic = None
    current_rows = {}
    seen_slugs = set()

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
                current_rows[slug] = (url, diff, notes)
                seen_slugs.add(slug)

    if current_topic is not None:
        sections.append((current_topic, current_rows))

    return sections, seen_slugs


def main():
    with open(README_PATH, "r", encoding="utf-8") as f:
        content = f.read()

    if START_MARKER not in content or END_MARKER not in content:
        raise RuntimeError("LeetCode Topics markers not found in README.md")

    before, rest = content.split(START_MARKER, 1)
    old_block, after = rest.split(END_MARKER, 1)

    sections, seen_slugs = parse_sections(old_block)

    folders = sorted(
        d for d in os.listdir(".")
        if os.path.isdir(d) and PROBLEM_FOLDER_RE.match(d)
    )
    missing_folders = [d for d in folders if d not in seen_slugs]

    if missing_folders:
        section_map = dict(sections)
        if "Uncategorized" not in section_map:
            section_map["Uncategorized"] = {}
            sections.append(("Uncategorized", section_map["Uncategorized"]))
        for slug in missing_folders:
            section_map["Uncategorized"][slug] = (
                f"{REPO_BASE_URL}/{slug}/",
                "🟡 Unknown",
                "Synced via LeetHub-3.0 *(categorize & add TC/SC)*",
            )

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
