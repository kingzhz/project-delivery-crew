#!/usr/bin/env python3
"""
数据流一致性检查器 — 检测跨文件的导入/导出一致性

用法:
    python data_flow_checker.py <target_dir> [--format json|table]
"""
import sys
import json
import argparse
import re
from pathlib import Path
from dataclasses import dataclass, asdict
from typing import List, Set, Dict


@dataclass
class Inconsistency:
    severity: str       # HIGH/MEDIUM
    file_path: str
    line: int
    description: str


# JS/TS 导入导出模式
IMPORT_RE = re.compile(r"""import\s+
    (?:{([^}]+)}|(\w+)|(\w+),\s*{([^}]+)}|(\*)\s+as\s+(\w+))
    \s+from\s+['"]([^'"]+)['"]""", re.VERBOSE)

EXPORT_RE = re.compile(r'export\s+(?:const|let|var|function|class|default\s+)?\s*(\w+)')


def extract_exports(content: str) -> Set[str]:
    """提取文件导出的符号"""
    return {m.group(1) for m in EXPORT_RE.finditer(content) if m.group(1)}


def extract_imports(content: str) -> List[tuple]:
    """提取文件导入: (模块路径, 导入符号)"""
    imports = []
    for m in IMPORT_RE.finditer(content):
        module = m.group(8)  # from '<module>'
        names = []
        if m.group(1):  # import { a, b }
            names = [n.strip().split(' as ')[-1].strip() for n in m.group(1).split(',')]
        elif m.group(2):  # import default
            names = [m.group(2)]
        elif m.group(5):  # import default, { a }
            names = [m.group(4)] + [n.strip().split(' as ')[-1].strip() for n in m.group(5).split(',')]
        if names:
            imports.append((module, names))
    return imports


def resolve_module_path(module: str, from_file: Path) -> List[Path]:
    """尝试解析 JS 模块路径"""
    candidates = []
    from_dir = from_file.parent
    if module.startswith('.'):
        resolved = (from_dir / module).resolve()
        candidates = [
            resolved.with_suffix('.ts'),
            resolved.with_suffix('.tsx'),
            resolved.with_suffix('.js'),
            resolved.with_suffix('.jsx'),
            resolved / 'index.ts',
            resolved / 'index.tsx',
            resolved / 'index.js',
        ]
    return [c for c in candidates if c.exists()]


def scan_directory(target: Path) -> List[Inconsistency]:
    inconsistencies = []

    # 收集所有文件的导出
    exports_map: Dict[str, Set[str]] = {}  # path -> {exported symbols}
    for f in target.rglob('*.{ts,tsx,js,jsx}'):
        parts = set(str(f).replace('\\', '/').split('/'))
        if parts & {'node_modules', '.git', 'dist', 'build', '.next'}:
            continue
        try:
            content = f.read_text(encoding='utf-8', errors='ignore')
        except Exception:
            continue
        exports_map[str(f)] = extract_exports(content)

    # 验证导入
    for file_path in target.rglob('*.{ts,tsx,js,jsx}'):
        parts = set(str(file_path).replace('\\', '/').split('/'))
        if parts & {'node_modules', '.git', 'dist', 'build', '.next'}:
            continue
        try:
            content = file_path.read_text(encoding='utf-8', errors='ignore')
        except Exception:
            continue

        for module, names in extract_imports(content):
            if not module.startswith('.'):
                continue  # 跳过 node_modules
            resolved = resolve_module_path(module, file_path)
            if not resolved:
                continue  # 无法解析，跳过

            for resolved_path in resolved:
                target_exports = exports_map.get(str(resolved_path), set())
                for name in names:
                    if name not in target_exports and name != 'default':
                        # 在原文中找到导入位置
                        for line_no, line in enumerate(content.split('\n'), 1):
                            if name in line and 'import' in line:
                                inconsistencies.append(Inconsistency(
                                    severity="HIGH",
                                    file_path=str(file_path),
                                    line=line_no,
                                    description=f"导入 '{name}' 在 {resolved_path.name} 中未导出",
                                ))
                                break
    return inconsistencies


def main():
    parser = argparse.ArgumentParser(description="数据流一致性检查")
    parser.add_argument('target', help='项目目录')
    parser.add_argument('--format', choices=['table', 'json'], default='table')
    args = parser.parse_args()

    target = Path(args.target)
    if not target.exists():
        print("错误: 目录不存在", file=sys.stderr)
        sys.exit(1)

    findings = scan_directory(target)

    if args.format == 'json':
        print(json.dumps({
            "total": len(findings),
            "findings": [asdict(f) for f in findings]
        }, ensure_ascii=False, indent=2))
    else:
        if not findings:
            print("✅ 导入/导出一致性检查通过")
        else:
            print(f"⚠️ 发现 {len(findings)} 处导入/导出不一致:\n")
            for f in findings:
                print(f"  [{f.severity}] {f.file_path}:{f.line}")
                print(f"     {f.description}")
                print()

    sys.exit(1 if findings else 0)


if __name__ == '__main__':
    main()
