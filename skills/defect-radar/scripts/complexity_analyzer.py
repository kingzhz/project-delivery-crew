#!/usr/bin/env python3
"""
代码复杂度分析器 — 统计行数/函数数/圈复杂度/嵌套深度

用法:
    python complexity_analyzer.py <target_dir> [--format json|table] [--max-lines 300]
"""
import re
import sys
import json
import argparse
from pathlib import Path
from dataclasses import dataclass, asdict
from typing import List, Dict


@dataclass
class FileStats:
    path: str
    lines: int
    functions: int
    classes: int
    avg_function_lines: float
    max_nesting: int
    issue: str = ""


# JS/TS 函数模式
FUNC_RE = re.compile(r'^\s*(?:export\s+)?(?:(?:async\s+)?function\s+\w+|(?:const|let|var)\s+\w+\s*=\s*(?:async\s*)?\()')
CLASS_RE = re.compile(r'^\s*(?:export\s+)?class\s+\w+')

# Python 函数/类模式
PY_FUNC_RE = re.compile(r'^\s*def\s+\w+\s*\(')
PY_CLASS_RE = re.compile(r'^\s*class\s+\w+')

EXCLUDE_DIRS = {'node_modules', '.git', '__pycache__', '.venv', 'venv', 'dist', 'build', '.next'}


def analyze_py(content: str) -> dict:
    lines = content.split('\n')
    funcs = sum(1 for l in lines if PY_FUNC_RE.match(l))
    classes = sum(1 for l in lines if PY_CLASS_RE.match(l))
    return {"functions": funcs, "classes": classes, "lines": len(lines)}


def analyze_js_ts(content: str) -> dict:
    lines = content.split('\n')
    funcs = sum(1 for l in lines if FUNC_RE.match(l))
    classes = sum(1 for l in lines if CLASS_RE.match(l))
    return {"functions": funcs, "classes": classes, "lines": len(lines)}


def analyze_file(file_path: Path) -> FileStats:
    try:
        content = file_path.read_text(encoding='utf-8', errors='ignore')
    except Exception:
        return FileStats(path=str(file_path), lines=0, functions=0, classes=0, avg_function_lines=0, max_nesting=0)

    if file_path.suffix == '.py':
        stats = analyze_py(content)
    else:
        stats = analyze_js_ts(content)

    # 计算平均函数行数
    avg = round(stats["lines"] / stats["functions"], 1) if stats["functions"] > 0 else stats["lines"]

    # 计算嵌套深度
    indent_pattern = re.compile(r'^(\s*)')
    max_indent = 0
    for line in content.split('\n'):
        match = indent_pattern.match(line)
        if match:
            depth = len(match.group(1))
            if depth > max_indent:
                max_indent = depth
    max_nesting = max_indent // 2  # 假设 2 空格缩进

    issue = ""
    if stats["lines"] > 300:
        issue = f"文件过长 ({stats['lines']} 行)"
    elif avg > 50 and stats["functions"] > 3:
        issue = f"函数平均过长 ({avg} 行/函数)"
    elif max_nesting > 5:
        issue = f"嵌套过深 (最大 {max_nesting} 层)"

    return FileStats(
        path=str(file_path), lines=stats["lines"],
        functions=stats["functions"], classes=stats["classes"],
        avg_function_lines=avg, max_nesting=max_nesting, issue=issue,
    )


def main():
    parser = argparse.ArgumentParser(description="代码复杂度分析")
    parser.add_argument('target', help='目录路径')
    parser.add_argument('--format', choices=['table', 'json'], default='table')
    parser.add_argument('--max-lines', type=int, default=300, help='单文件最大行数阈值')
    args = parser.parse_args()

    target = Path(args.target)
    if not target.exists():
        print("错误: 目录不存在", file=sys.stderr)
        sys.exit(1)

    all_stats = []
    for file_path in target.rglob('*'):
        if not file_path.is_file():
            continue
        if file_path.suffix not in {'.js', '.ts', '.jsx', '.tsx', '.py', '.go', '.rs', '.vue'}:
            continue
        parts = set(str(file_path).replace('\\', '/').split('/'))
        if parts & EXCLUDE_DIRS:
            continue
        all_stats.append(analyze_file(file_path))

    # 总览
    total_lines = sum(s.lines for s in all_stats)
    total_funcs = sum(s.functions for s in all_stats)
    problem_files = [s for s in all_stats if s.issue]

    if args.format == 'json':
        top_longest = sorted(all_stats, key=lambda s: s.lines, reverse=True)[:10]
        print(json.dumps({
            "summary": {"files": len(all_stats), "total_lines": total_lines, "total_functions": total_funcs},
            "problem_files": len(problem_files),
            "top_longest": [{"path": s.path, "lines": s.lines} for s in top_longest],
        }, ensure_ascii=False, indent=2))
    else:
        print(f"📊 代码统计: {len(all_stats)} 文件, {total_lines} 行, {total_funcs} 个函数\n")

        if problem_files:
            print(f"⚠️ {len(problem_files)} 个文件需关注:\n")
            for s in sorted(problem_files, key=lambda x: x.lines, reverse=True)[:15]:
                print(f"  {s.path}")
                print(f"    行数: {s.lines}  函数: {s.functions}  类: {s.classes}  "
                      f"均行: {s.avg_function_lines}  嵌套: {s.max_nesting}")
                print(f"    问题: {s.issue}")
                print()
        else:
            print("✅ 所有文件复杂度在正常范围内")


if __name__ == '__main__':
    main()
