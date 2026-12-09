"""Build the three GitHub pages of autobyteus-757 from page-texts.md v4, word for word.

usage: python3 -I build_pages.py PAGE_TEXTS ORG_WT WORKSPACE_WT SKILLS_WT [--pictures]

Without --pictures, the `[picture: ...]` lines (and the blank line after each) are left out.
With --pictures, each becomes a Markdown image of its file.
"""
import re
import sys
from pathlib import Path

PICTURES = {
    "images/agent-team-run.png": "An agent team working on a Task in the AutoByteus desktop app",
    "docs/images/readme/agent-team-run.png": "An agent team working on a Task in the AutoByteus desktop app",
    "docs/images/autobyteus-skills-page.png": "Skills in the AutoByteus desktop app",
}
SAME_FOUR = '(the same four items as the organization page, word for word, followed by "Local-first and open source.")'


# The founder's change after v4 (2026-12-09): "can you use this video in the github page
# https://www.youtube.com/watch?v=hzZEj8Mg29s this is our demo video".
VIDEO = [
    ("https://img.youtube.com/vi/_z7Scq7XDmc/hqdefault.jpg", "https://img.youtube.com/vi/hzZEj8Mg29s/maxresdefault.jpg"),
    ("https://www.youtube.com/watch?v=_z7Scq7XDmc", "https://www.youtube.com/watch?v=hzZEj8Mg29s"),
]


def blocks(text):
    found = re.findall(r"^```markdown\n(.*?)^```$", text, flags=re.S | re.M)
    if len(found) != 3:
        sys.exit(f"expected 3 markdown blocks, found {len(found)}")
    for old, new in VIDEO:
        if found[0].count(old) != 1:
            sys.exit(f"organization block: {old} not found once")
        found[0] = found[0].replace(old, new)
    return found


def pictures(block, with_pictures):
    out = []
    lines = block.split("\n")
    i = 0
    while i < len(lines):
        line = lines[i]
        if line.startswith("[picture: "):
            path = line[len("[picture: "):].split(" ", 1)[0]
            if path not in PICTURES:
                sys.exit(f"unknown picture {path}")
            if with_pictures:
                out.append(f"![{PICTURES[path]}]({path})")
            else:
                i += 1
                if i < len(lines) and lines[i] == "":
                    i += 1
                continue
        else:
            out.append(line)
        i += 1
    return "\n".join(out)


def supports_items(org_block):
    lines = org_block.split("\n")
    start = lines.index("## Supports") + 2
    end = lines.index("Local-first and open source.")
    return "\n".join(lines[start:end + 1])


def main():
    args = [a for a in sys.argv[1:] if not a.startswith("--")]
    with_pictures = "--pictures" in sys.argv
    page_texts, org_wt, ws_wt, skills_wt = (Path(a) for a in args)
    org, ws_top, skills_top = blocks(page_texts.read_text())

    if ws_top.count(SAME_FOUR) != 1:
        sys.exit("workspace block: the 'same four items' line not found once")
    ws_top = ws_top.replace(SAME_FOUR, supports_items(org))

    # 1. Organization page: the whole file.
    (org_wt / "profile/README.md").write_text(pictures(org, with_pictures))

    # 2. Workspace README: new top, then everything from "## Workspace projects" unchanged.
    ws_readme = ws_wt / "README.md"
    old = ws_readme.read_text()
    marker = "\n## Workspace projects\n"
    if old.count(marker) != 1:
        sys.exit("workspace README: '## Workspace projects' not found once")
    rest = old[old.index(marker) + 1:]
    ws_readme.write_text(pictures(ws_top, with_pictures) + "\n" + rest)

    # 3. Skills README: new top, heading renamed, deprecated entry moved last.
    sk_readme = skills_wt / "README.md"
    old = sk_readme.read_text()
    for marker in ("\n## Skill Infographics\n", "\n## Skills\n"):
        if marker in old:
            rest = old[old.index(marker) + 1:]
            break
    else:
        sys.exit("skills README: list heading not found")
    rest = rest.replace("## Skill Infographics\n", "## Skills\n", 1)
    dep_start = "### Software Engineering Workflow Skill\n"
    guides = "## Engineering Guides\n"
    if dep_start in rest and "## Deprecated\n" not in rest:
        a = rest.index(dep_start)
        b = rest.index("\n### ", a + len(dep_start)) + 1
        entry = rest[a:b]
        rest = rest[:a] + rest[b:]
        g = rest.index(guides)
        rest = rest[:g] + "## Deprecated\n\n" + entry + rest[g:]
    sk_readme.write_text(pictures(skills_top, with_pictures) + "\n" + rest)


if __name__ == "__main__":
    main()
