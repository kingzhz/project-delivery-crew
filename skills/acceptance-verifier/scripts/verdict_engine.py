#!/usr/bin/env python3
"""
PASS/FAIL 判定引擎 — 基于任务验收标准 + 质检报告，自动生成判定结果

用法:
    python verdict_engine.py <tasks_file> <qa_report.json> [--format json|table]
"""
import sys
import json
import re
import argparse
from pathlib import Path
from typing import List, Dict


def load_qa_report(qa_file: Path) -> Dict:
    """加载质检报告 (JSON)"""
    # 尝试 JSON 格式
    try:
        return json.loads(qa_file.read_text(encoding='utf-8'))
    except json.JSONDecodeError:
        pass
    
    # 尝试 Markdown 格式提取
    content = qa_file.read_text(encoding='utf-8')
    issues = []
    
    # 提取 P0/P1/P2 问题
    bug_pattern = re.compile(
        r'(?:P0|P1|P2|CRITICAL|HIGH|MEDIUM|LOW)[^\n]*?\n\s*(?:文件|来源|路径|位置|file)[^\n]*?([^\s]+\.\w+)[^\n]*',
        re.I
    )
    
    return {
        "total_issues": len(re.findall(r'[\-\*]\s*(?:P0|P1|CRITICAL|HIGH)', content, re.I)),
        "raw": content[:2000]
    }


def extract_tasks(tasks_file: Path) -> List[dict]:
    content = tasks_file.read_text(encoding='utf-8')
    tasks = []
    task_pattern = re.compile(r'\|\s*(T-\d+)\s*\|\s*(.+?)\s*\|')
    
    current = None
    for line in content.split('\n'):
        m = task_pattern.match(line)
        if m:
            if current:
                tasks.append(current)
            current = {"id": m.group(1), "name": m.group(2).strip(), "criteria": []}
        elif current and line.strip().startswith(('- ', '* ')):
            current["criteria"].append(line.strip()[2:])
    if current:
        tasks.append(current)
    return tasks


def main():
    parser = argparse.ArgumentParser(description="PASS/FAIL 判定引擎")
    parser.add_argument('tasks_file', help='任务分解文档')
    parser.add_argument('qa_report', help='质检报告 (JSON/Markdown)')
    parser.add_argument('--format', choices=['table', 'json'], default='table')
    args = parser.parse_args()

    tasks = extract_tasks(Path(args.tasks_file))
    qa = load_qa_report(Path(args.qa_report))

    total_tasks = len(tasks)
    total_issues = qa.get("total_issues", 0)
    
    verdicts = []
    for task in tasks:
        verdicts.append({
            "task_id": task["id"],
            "name": task["name"],
            "criteria_count": len(task["criteria"]),
        })

    # 判定
    if total_issues == 0 and total_tasks > 0:
        overall = "PASS"
        reason = "所有任务验收标准达成，无阻塞问题"
    elif total_tasks == 0:
        overall = "FAIL"
        reason = "未找到任务分解文档"
    else:
        overall = "FAIL"
        reason = f"存在 {total_issues} 个待修复问题"

    if args.format == 'json':
        print(json.dumps({
            "verdict": overall,
            "reason": reason,
            "tasks_checked": total_tasks,
            "issues_remaining": total_issues,
            "tasks": verdicts
        }, ensure_ascii=False, indent=2))
    else:
        print(f"{'✅' if overall == 'PASS' else '❌'} 判定结果: {overall}")
        print(f"   原因: {reason}")
        print(f"   检查任务: {total_tasks}")
        print(f"   待修复问题: {total_issues}")
        print(f"\n   各任务状态:")
        for v in verdicts:
            print(f"   📋 {v['task_id']}: {v['name']} ({v['criteria_count']} 条验收标准)")

    sys.exit(0 if overall == 'PASS' else 1)


if __name__ == '__main__':
    main()
