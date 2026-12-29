#!/usr/bin/env python3
"""Initialize a declaration-form project workspace from bundled templates.

Usage:
    python init_state.py <project_dir> [--force]
    python init_state.py --root <项目主目录> --task <渠道类型> [--short 项目简称] [--new]
    python init_state.py --root <项目主目录> --task <渠道类型> --resolve

Folder name: 申报书_<task>_<short|待定>_<unix秒级时间戳>
Only the task folder name carries a unix timestamp; no timestamps are written into file contents.
Illegal filename characters are replaced with "、", e.g. 国培/省培 -> 国培、省培.

Default behaviour: if a folder for the same task+short already exists, reuse it (existing files
are skipped). Only folders that actually contain 进度记录.md count as reusable task folders;
a same-named folder without 进度记录.md is never written into. If none matches the short but
the task has exactly one candidate folder, reuse that one too (renaming the short does not
create a new task). If several candidates exist and none matches the short, the script stops
and lists them instead of guessing. Pass --new to force a new folder. --resolve lists
candidates with the project name recorded in each 进度记录.md.

Creates the project directory plus drafts/正文/, drafts/表单/, drafts/素材/, final/, 图件/, 附件/ subdirectories,
and copies the two templates under the filenames the skill reads at runtime:
constraint-card.md -> 项目口径.md, declaration-state.md -> 进度记录.md.
Existing files are skipped unless --force is passed.

--force OVERWRITES 项目口径.md and 进度记录.md in place, discarding anything the user has already
filled in. Before overwriting it writes a one-time backup copy (<name>.bak next to the file),
but use it only to reset a template deliberately, and ask the user first.
--stamp pins the unix second used in the folder name; default is the current time. It only affects
the folder name, never file contents, and never changes an existing folder.
"""
import argparse
import re
import shutil
import time
from pathlib import Path

SKILL_ROOT = Path(__file__).resolve().parent.parent
TEMPLATES = SKILL_ROOT / "templates"

# template filename -> runtime filename in the project directory
RENAME = {
    "constraint-card.md": "项目口径.md",
    "declaration-state.md": "进度记录.md",
}

ILLEGAL = '\\/:*?"<>|'


def safe(name: str) -> str:
    """Replace characters illegal in Windows filenames with the Chinese comma-like mark 、."""
    for ch in ILLEGAL:
        name = name.replace(ch, "、")
    name = re.sub(r"\s+", " ", name).strip()
    return name.rstrip(".") or "待定"


def task_prefix(task: str) -> str:
    return f"申报书_{safe(task)}_"


def resolve_candidates(root: Path, task: str):
    prefix = task_prefix(task)
    return sorted(p for p in root.glob(prefix + "*") if p.is_dir())


def is_task_folder(p: Path) -> bool:
    """A reusable task folder must contain 进度记录.md (skill rule: never write into
    a directory that has no state file)."""
    return (p / "进度记录.md").exists()


def project_name(candidate: Path) -> str:
    """Read the 项目名称 line from 进度记录.md, if present."""
    state = candidate / "进度记录.md"
    try:
        text = state.read_text(encoding="utf-8")
    except OSError:
        return "（无进度记录.md）"
    m = re.search(r"^- 项目名称[：:][ \t]*(\S.*)$", text, re.MULTILINE)
    return m.group(1).strip() if m else "（未填）"


def resolve_target(args) -> Path:
    if args.project_dir:
        return Path(args.project_dir)
    if not (args.root and args.task):
        raise SystemExit("need <project_dir>, or --root together with --task")
    root = Path(args.root)
    short = safe(args.short or "待定")
    prefix = f"{task_prefix(args.task)}{short}_"
    if not args.new:
        # 1) 同 task + 同简称且含进度记录.md：直接复用
        exact = [p for p in sorted(root.glob(prefix + "*")) if p.is_dir() and is_task_folder(p)]
        if len(exact) == 1:
            print(f"reuse: {exact[0]}")
            return exact[0]
        if len(exact) > 1:
            listing = "\n".join(f"  {p}\t项目名称：{project_name(p)}" for p in exact)
            raise SystemExit(
                "同一渠道+简称下存在多个有效任务目录，无法唯一确定，未创建也未写入：\n"
                f"{listing}\n"
                "请用 --short 指定，或直接把目标目录作为参数传入。"
            )
        # 2) 同 task 只有唯一含进度记录的候选：简称从“待定”改为正式名不算新任务，复用
        same_task = [p for p in resolve_candidates(root, args.task) if is_task_folder(p)]
        if len(same_task) == 1:
            print(f"reuse (only candidate for this task): {same_task[0]}")
            print(f"  project name: {project_name(same_task[0])}")
            return same_task[0]
        # 3) 多个候选且简称对不上（或仅有无进度记录的同名目录）：不猜，列出来让用户选
        if len(same_task) > 1:
            listing = "\n".join(f"  {p}\t项目名称：{project_name(p)}" for p in same_task)
            raise SystemExit(
                "同一渠道下存在多个任务目录，无法按简称唯一确定，未创建也未写入：\n"
                f"{listing}\n"
                "请用 --short 指定其中一个的简称，或直接把目标目录作为参数传入。"
            )
    stamp = int(args.stamp or time.time())
    while (root / f"{prefix}{stamp}").exists():
        stamp += 1
    return root / f"{prefix}{stamp}"


def main() -> int:
    ap = argparse.ArgumentParser(description="Initialize a grant proposal workspace.")
    ap.add_argument("project_dir", nargs="?", help="target project directory")
    ap.add_argument("--root", help="项目主目录（配合 --task 自动命名任务文件夹）")
    ap.add_argument("--task", help="渠道+项目类型简称，如 国自然面上")
    ap.add_argument("--short", help="项目简称，缺省为 待定")
    ap.add_argument("--stamp", help="时间戳（Unix 秒），缺省为当前时间")
    ap.add_argument("--new", action="store_true",
                    help="同 task+short 已存在时仍新建任务目录（默认复用已有目录）")
    ap.add_argument("--resolve", action="store_true",
                    help="只列出 --root 下匹配 --task 的已有任务目录及其项目名，不创建")
    ap.add_argument("--force", action="store_true",
                    help="覆盖已存在的模板文件（会冲掉用户已填的项目口径与进度记录；先备份）")
    args = ap.parse_args()

    if args.resolve:
        if not (args.root and args.task):
            raise SystemExit("--resolve needs --root and --task")
        hits = resolve_candidates(Path(args.root), args.task)
        for p in hits:
            print(f"{p}\t项目名称：{project_name(p)}")
        print(f"matches: {len(hits)}")
        return 0

    target = resolve_target(args)
    target.mkdir(parents=True, exist_ok=True)
    for sub in ("drafts", "drafts/正文", "drafts/表单", "drafts/素材", "final", "图件", "附件"):
        (target / sub).mkdir(parents=True, exist_ok=True)

    for src in sorted(TEMPLATES.iterdir()):
        if not src.is_file():
            continue
        dst = target / RENAME.get(src.name, src.name)
        if dst.exists() and not args.force:
            print(f"skip (exists): {dst.name}")
            continue
        if dst.exists() and args.force:
            backup = dst.with_name(dst.name + ".bak")
            shutil.copy2(dst, backup)
            print(f"backup: {backup.name}")
        shutil.copy2(src, dst)
        print(f"created: {dst}")

    print(f"workspace ready: {target}")
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
