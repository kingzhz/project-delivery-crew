#!/usr/bin/env python3
"""
代码统计器 — 全量统计项目代码行数/语言分布/注释率

用法:
    python code_stats.py <target_dir> [--format json|table]
"""
import sys
import re
import json
import argparse
from pathlib import Path
from collections import defaultdict

EXCLUDE_DIRS = {'node_modules', '.git', '__pycache__', '.venv', 'venv', 'dist', 'build', '.next', 'coverage'}

LANG_MAP = {
    '.js': 'JavaScript', '.ts': 'TypeScript', '.jsx': 'JSX', '.tsx': 'TSX',
    '.py': 'Python', '.go': 'Go', '.rs': 'Rust', '.java': 'Java',
    '.css': 'CSS', '.scss': 'SCSS', '.html': 'HTML', '.vue': 'Vue',
    '.md': 'Markdown', '.json': 'JSON', '.yaml': 'YAML', '.yml': 'YAML',
    '.sh': 'Shell', '.sql': 'SQL',
}

COMMENT_PATTERNS = {
    '.js': (r'^\s*//', r'^\s*/\*'), '.ts': (r'^\s*//', r'^\s*/\*'),
    '.jsx': (r'^\s*//', r'^\s*/\*'), '.tsx': (r'^\s*//', r'^\s*/\*'),
    '.py': (r'^\s*#', r'^\s*"""'), '.go': (r'^\s*//', r'^\s*/\*'),
    '.rs': (r'^\s*//', r'^\s*/\*'), '.java': (r'^\s*//', r'^\s*/\*'),
    '.css': (r'^\s*/\*', ), '.scss': (r'^\s*//', r'^\s*/\*'),
}


def count_file(file_path: Path) -> dict:
    try:
        lines = file_path.read_text(encoding='utf-8', errors='ignore').split('\n')
    except Exception:
        return {"total": 0, "code": 0, "comment": 0, "blank": 0}

    total = len(lines)
    blank = sum(1 for l in lines if not l.strip())
    non_blank = total - blank

    comment_count = 0
    patterns = COMMENT_PATTERNS.get(file_path.suffix)
    if patterns:
        for l in lines:
            l = l.strip()
            if any(re.match(p, l) for p in patterns):
                comment_count += 1

    return {"total": total, "code": non_blank - comment_count, "comment": comment_count, "blank": blank}


def main():
    parser = argparse.ArgumentParser(description="代码统计器")
    parser.add_argument('target', help='目录路径')
    parser.add_argument('--format', choices=['table', 'json'], default='table')
    args = parser.parse_args()

    target = Path(args.target)
    if not target.exists():
        print("错误: 目录不存在", file=sys.stderr)
        sys.exit(1)

    by_lang = defaultdict(lambda: {"files": 0, "total": 0, "code": 0, "comment": 0, "blank": 0})

    for file_path in target.rglob('*'):
        if not file_path.is_file():
            continue
        parts = set(str(file_path).replace('\\', '/').split('/'))
        if parts & EXCLUDE_DIRS:
            continue

        lang = LANG_MAP.get(file_path.suffix, 'Other')
        stats = count_file(file_path)
        by_lang[lang]["files"] += 1
        for k in ("total", "code", "comment", "blank"):
            by_lang[lang][k] += stats[k]

    overall = {"files": sum(v["files"] for v in by_lang.values()),
               "total": sum(v["total"] for v in by_lang.values()),
               "code": sum(v["code"] for v in by_lang.values()),
               "comment": sum(v["comment"] for v in by_lang.values()),
               "blank": sum(v["blank"] for v in by_lang.values())}

    if args.format == 'json':
        print(json.dumps({"summary": overall, "by_language": dict(by_lang)}, ensure_ascii=False, indent=2))
    else:
        print(f"📊 代码统计: {overall['files']} 文件, {overall['total']} 行 "
              f"(代码 {overall['code']}, 注释 {overall['comment']}, 空行 {overall['blank']})\n")
        print(f"{'语言':<15} {'文件':<6} {'总行':<8} {'代码':<8} {'注释':<8} {'空行':<8}")
        print("-" * 55)
        for lang in sorted(by_lang.keys()):
            s = by_lang[lang]
            print(f"{lang:<15} {s['files']:<6} {s['total']:<8} {s['code']:<8} {s['comment']:<8} {s['blank']:<8}")


if __name__ == '__main__':
    main()
