#!/usr/bin/env python3
"""
验收覆盖率检查器 — 将任务分解中的验收标准与代码实现做映射比对

用法:
    python coverage_checker.py <tasks_file> <code_dir> [--format json|table]
"""
import sys
import re
import json
import argparse
from pathlib import Path
from typing import List, Dict, Set


def extract_functions(content: str, lang: str) -> Set[str]:
    """提取代码中的函数名/组件名"""
    funcs = set()
    if lang in ('.js', '.ts', '.jsx', '.tsx'):
        funcs.update(re.findall(r'(?:export\s+)?(?:async\s+)?function\s+(\w+)', content))
        funcs.update(re.findall(r'(?:export\s+)?const\s+(\w+)\s*=\s*(?:async\s*)?\(', content))
    elif lang == '.py':
        funcs.update(re.findall(r'def\s+(\w+)', content))
    elif lang == '.go':
        funcs.update(re.findall(r'func\s+(\w+)', content))
    return funcs


def extract_tasks(tasks_file: Path) -> List[dict]:
    """从任务文档提取验收标准"""
    content = tasks_file.read_text(encoding='utf-8')
    tasks = []
    
    # 解析任务行: T-xxx | 名称 | ...
    task_pattern = re.compile(r'\|\s*(T-\d+)\s*\|\s*(.+?)\s*\|')
    ac_pattern = re.compile(r'[\-\*]\s+(.+?)(?:\n|$)')
    
    current_task = None
    for line in content.split('\n'):
        match = task_pattern.match(line)
        if match:
            if current_task:
                tasks.append(current_task)
            current_task = {"id": match.group(1), "name": match.group(2).strip(), "criteria": []}
        elif current_task and ac_pattern.match(line):
            current_task["criteria"].append(ac_pattern.match(line).group(1).strip())
    
    if current_task:
        tasks.append(current_task)
    return tasks


def main():
    parser = argparse.ArgumentParser(description="验收覆盖率检查")
    parser.add_argument('tasks_file', help='任务分解文档')
    parser.add_argument('code_dir', help='代码目录')
    parser.add_argument('--format', choices=['table', 'json'], default='table')
    args = parser.parse_args()

    tasks_path = Path(args.tasks_file)
    code_path = Path(args.code_dir)
    if not tasks_path.exists() or not code_path.exists():
        print("错误: 文件或目录不存在", file=sys.stderr)
        sys.exit(1)

    tasks = extract_tasks(tasks_path)
    
    # 收集所有代码函数名
    all_funcs = set()
    for f in code_path.rglob('*.{ts,tsx,js,jsx,py,go,rs}'):
        try:
            content = f.read_text(encoding='utf-8', errors='ignore')
        except Exception:
            continue
        all_funcs.update(extract_functions(content, f.suffix))

    # 简单覆盖率估算 (按函数名匹配关键词)
    keyword_re = re.compile(r'[A-Z]?[a-z]+|[A-Z]+(?=[A-Z][a-z]|\d|\b)')
    results = []
    for task in tasks:
        task_words = set()
        for word in keyword_re.findall(task["name"]):
            task_words.add(word.lower())
        
        matched = set()
        for func in all_funcs:
            func_words = set(w.lower() for w in keyword_re.findall(func))
            if task_words & func_words:
                matched.add(func)
        
        results.append({
            "task_id": task["id"],
            "name": task["name"],
            "criteria_count": len(task["criteria"]),
            "matched_functions": list(matched)[:5],  # top 5
            "match_count": len(matched),
            "status": "COVERED" if matched else "UNCOVERED"
        })

    covered = sum(1 for r in results if r["status"] == "COVERED")
    uncovered = sum(1 for r in results if r["status"] == "UNCOVERED")

    if args.format == 'json':
        print(json.dumps({
            "total_tasks": len(results),
            "covered": covered,
            "uncovered": uncovered,
            "tasks": results
        }, ensure_ascii=False, indent=2))
    else:
        print(f"📋 验收覆盖率: {covered}/{len(results)} 任务已覆盖 ({uncovered} 未覆盖)\n")
        for r in results:
            icon = "✅" if r["status"] == "COVERED" else "❌"
            print(f"  {icon} {r['task_id']}: {r['name']}")
            if r["matched_functions"]:
                print(f"     匹配: {', '.join(r['matched_functions'][:3])}")
            print()

    sys.exit(1 if uncovered > 0 else 0)


if __name__ == '__main__':
    main()
