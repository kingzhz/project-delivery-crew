#!/usr/bin/env python3
"""
代码异味检测器 — 基于模式匹配检测常见代码坏味道

用法:
    python code_smell_detector.py <target_dir> [--format json|table]
"""
import re
import sys
import json
import argparse
from pathlib import Path
from dataclasses import dataclass, asdict
from typing import List


@dataclass
class Smell:
    category: str       # 结构/命名/逻辑/异步
    severity: str       # HIGH/MEDIUM/LOW
    file_path: str
    line: int
    description: str


# 代码异味检测规则
RULES = [
    # --- 结构异味 ---
    (re.compile(r'^.{200,}$'), "结构", "HIGH", "单行过长(>200字符)，应拆分"),
    (re.compile(r'^\s*\)\s*;\s*$'), "结构", "MEDIUM", "多余的括号分号模式(疑似误拼接)"),
    (re.compile(r'if\s*\([^)]{80,}\)'), "结构", "MEDIUM", "if条件过长(>80字符)，应提取具名变量"),

    # --- 命名异味 ---
    (re.compile(r'\b(?:data|info|temp|tmp|foo|bar|baz)\s*[=:(]'), "命名", "LOW", "无意义变量名(data/info/temp/foo等)"),
    (re.compile(r'\b[a-z]{1,2}\s*[=:(]'), "命名", "LOW", "单字母/双字母变量名(非循环变量)"),
    (re.compile(r'\bFlag\b'), "命名", "LOW", "变量名含'Flag'(应用具名布尔值)"),

    # --- 逻辑异味 ---
    (re.compile(r'if\s*\([^)]+\)\s*\{?\s*return\s+true;\s*\}?\s*return\s+false'), "逻辑", "LOW", "可直接返回布尔表达式，无需if-return"),
    (re.compile(r'if\s*\([^)]+\)\s*\{?\s*return\s+true;\s*\}?\s*else\s*\{?\s*return\s+false'), "逻辑", "LOW", "if-return-true-else-return-false 可简化"),
    (re.compile(r'\.then\s*\(\s*\([^)]*\)\s*=>\s*\{'), "逻辑", "MEDIUM", "then回调可省略花括号(单表达式)"),
    (re.compile(r'catch\s*\(\s*\w+\s*\)\s*\{\s*\}'), "逻辑", "HIGH", "空catch块(静默吞异常)"),
    (re.compile(r'catch\s*\(\s*\w+\s*\)\s*\{?\s*console\.\w+'), "逻辑", "MEDIUM", "catch仅打印日志未处理异常"),
    (re.compile(r'console\.log\s*\('), "逻辑", "LOW", "残留console.log(生产环境应移除)"),
    (re.compile(r'debugger\b'), "逻辑", "MEDIUM", "残留debugger语句"),

    # --- 异步异味 ---
    (re.compile(r'setTimeout\s*\(\s*\w+\s*,\s*0\s*\)'), "异步", "LOW", "setTimeout(..., 0) 应改用Promise"),
    (re.compile(r'await\s+[^({\[]+\.(forEach|map|filter)\s*\('), "异步", "HIGH", "forEach/map内await不会等待(应用for-of)"),
    (re.compile(r'new Promise\s*\(\s*\(\s*(resolve|reject)\s*,?\s*(reject|resolve)?\s*\)'), "异步", "LOW", "手动new Promise(可改用async/await)"),

    # --- 类型安全 ---
    (re.compile(r'\.getElementById\s*\([^)]+\)\s*\.value'), "类型", "LOW", "getElement.value 应做空值检查"),
    (re.compile(r'as\s+any\b'), "类型", "MEDIUM", "TypeScript as any(绕过类型检查)"),
    (re.compile(r'@ts-ignore'), "类型", "MEDIUM", "@ts-ignore(应修复而非忽略)"),
]

EXCLUDE_DIRS = {'node_modules', '.git', '__pycache__', '.venv', 'venv', 'dist', 'build', '.next', 'coverage'}


def scan_directory(target: Path) -> List[Smell]:
    smells = []
    for file_path in target.rglob('*'):
        if not file_path.is_file():
            continue
        if file_path.suffix not in {'.js', '.ts', '.jsx', '.tsx', '.py', '.go', '.rs', '.java', '.c', '.cpp', '.h', '.vue', '.svelte'}:
            continue
        parts = set(str(file_path).replace('\\', '/').split('/'))
        if parts & EXCLUDE_DIRS:
            continue
        try:
            lines = file_path.read_text(encoding='utf-8', errors='ignore').split('\n')
        except Exception:
            continue
        for line_no, line in enumerate(lines, 1):
            for pattern, category, severity, desc in RULES:
                if pattern.search(line):
                    smells.append(Smell(
                        category=category, severity=severity,
                        file_path=str(file_path), line=line_no,
                        description=desc,
                    ))
    return smells


def main():
    parser = argparse.ArgumentParser(description="代码异味检测器")
    parser.add_argument('target', help='项目目录')
    parser.add_argument('--format', choices=['table', 'json'], default='table')
    args = parser.parse_args()

    target = Path(args.target)
    if not target.exists():
        print("错误: 目录不存在", file=sys.stderr)
        sys.exit(1)

    smells = scan_directory(target)
    high = sum(1 for s in smells if s.severity == "HIGH")

    if args.format == 'json':
        print(json.dumps({
            "total": len(smells),
            "high": high,
            "by_category": {c: sum(1 for s in smells if s.category == c) for c in {"结构","命名","逻辑","异步","类型"}},
            "smells": [asdict(s) for s in smells]
        }, ensure_ascii=False, indent=2))
    else:
        if not smells:
            print("✅ 未检测到代码异味")
        else:
            print(f"🔍 代码异味: {len(smells)} 处 ({high} HIGH)\n")
            for cat in ["逻辑", "结构", "异步", "命名", "类型"]:
                items = [s for s in smells if s.category == cat]
                if items:
                    print(f"  [{cat}]: {len(items)} 处")
            print("\nHigh 优先级:")
            for s in smells:
                if s.severity == "HIGH":
                    print(f"  ⚠️ [{s.category}] {s.file_path}:{s.line} - {s.description}")

    sys.exit(0)  # 异味不阻塞，仅参考


if __name__ == '__main__':
    main()
