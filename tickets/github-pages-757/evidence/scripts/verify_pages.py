"""Check the three pages against page-texts.md v4 and the old READMEs (AC-001, AC-005, skills entries).

usage: python3 -I verify_pages.py PAGE_TEXTS ORG_README WS_README WS_OLD SKILLS_README SKILLS_OLD [--pictures]
"""
import re
import sys
from pathlib import Path

sys.path.insert(0, str(Path(__file__).parent))
import build_pages as bp  # noqa: E402

args = [a for a in sys.argv[1:] if not a.startswith("--")]
with_pictures = "--pictures" in sys.argv
page_texts, org, ws, ws_old, sk, sk_old = (Path(a).read_text() for a in args)
org_block, ws_top, sk_top = bp.blocks(page_texts)
ws_top = ws_top.replace(bp.SAME_FOUR, bp.supports_items(org_block))
failures = []


def check(name, ok):
    print(("PASS " if ok else "FAIL ") + name)
    if not ok:
        failures.append(name)


def sections(text, level):
    parts = re.split(rf"^(?=#{{1,{level}}} )", text, flags=re.M)
    return {p.split("\n", 1)[0]: p for p in parts if p.startswith("#" * level + " ")}


exp_org = bp.pictures(org_block, with_pictures)
check("org page equals page-texts §1", org == exp_org)
check("org page picture lines " + ("present" if with_pictures else "absent"),
      ("![" in org.split("## Supports")[0]) == with_pictures and "[picture:" not in org)

exp_ws_top = bp.pictures(ws_top, with_pictures)
check("workspace README starts with page-texts §2", ws.startswith(exp_ws_top + "\n## Workspace projects\n"))
old_rest = ws_old[ws_old.index("## Workspace projects\n"):]
new_rest = ws[ws.index("## Workspace projects\n"):]
check("workspace README developer content unchanged byte for byte", old_rest == new_rest)
old_h = re.findall(r"^## .*$", old_rest, flags=re.M)
new_h = re.findall(r"^## .*$", new_rest, flags=re.M)
check(f"workspace README keeps all {len(old_h)} ## headings from Workspace projects to License", old_h == new_h)
check("workspace README has the Docker anchor target", "\n## Run The Published Server Docker\n" in ws)
check("workspace README has the custom application anchor target", "\n## Custom application development\n" in ws)

exp_sk_top = bp.pictures(sk_top, with_pictures)
check("skills README starts with page-texts §3", sk.startswith(exp_sk_top + "\n## Skills\n"))
old_entries = sections(sk_old, 3)
new_entries = sections(sk, 3)
check(f"skills README keeps all {len(old_entries)} entries unchanged", old_entries == new_entries)
order_old = [h for h in re.findall(r"^### .*$", sk_old, flags=re.M) if "Software Engineering Workflow" not in h]
order_new = re.findall(r"^### .*$", sk, flags=re.M)
check("skills README order: same order, deprecated entry last",
      order_new == order_old + ["### Software Engineering Workflow Skill"])
h2 = re.findall(r"^## .*$", sk, flags=re.M)
check("skills README headings: Skills, Deprecated, Engineering Guides", h2 == ["## Skills", "## Deprecated", "## Engineering Guides"])
check("skills README Engineering Guides unchanged",
      sk[sk.index("## Engineering Guides"):] == sk_old[sk_old.index("## Engineering Guides"):])

print("RESULT", "FAIL" if failures else "PASS")
sys.exit(1 if failures else 0)
