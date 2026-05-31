#!/usr/bin/env python3
"""
OWASP Top 10 合规检查器 — 检查项目是否符合 OWASP 安全标准

用法:
    python owasp_checker.py <target_dir> [--format json|table]
"""
import re
import sys
import json
import argparse
from pathlib import Path
from dataclasses import dataclass, asdict
from typing import List


@dataclass
class OwaspFinding:
    owasp_id: str
    title: str
    severity: str
    file_path: str
    line: int
    description: str


# OWASP 检测规则
CHECKS = [
    # A01:2021 - 访问控制失效
    {
        "id": "A01:2021", "title": "访问控制失效",
        "patterns": [
            (re.compile(r'@Public\b'), "公开端点未加认证", "HIGH"),
            (re.compile(r'roles\s*=\s*\[\s*["\']\*["\']\s*\]'), "角色配置使用通配符 *", "HIGH"),
        ]
    },
    # A02:2021 - 加密失效
    {
        "id": "A02:2021", "title": "加密失效",
        "patterns": [
            (re.compile(r'md5\s*\('), "使用MD5(已不安全)", "HIGH"),
            (re.compile(r'SHA-?1\b', re.I), "使用SHA1(已不安全)", "HIGH"),
            (re.compile(r'Math\.random\(\)'), "使用 Math.random() 做安全随机", "MEDIUM"),
        ]
    },
    # A03:2021 - 注入
    {
        "id": "A03:2021", "title": "注入漏洞",
        "patterns": [
            (re.compile(r'\.execute\s*\(\s*f["\'].*\$'), "疑似SQL字符串拼接", "CRITICAL"),
            (re.compile(r'\.exec\s*\(\s*["\'].*\+'), "疑似SQL拼接", "CRITICAL"),
            (re.compile(r'document\.innerHTML\s*='), "使用innerHTML(XSS风险)", "HIGH"),
            (re.compile(r'dangerouslySetInnerHTML'), "使用 dangerouslySetInnerHTML (React XSS)", "HIGH"),
            (re.compile(r'eval\s*\('), "使用 eval()", "HIGH"),
        ]
    },
    # A04:2021 - 不安全设计
    {
        "id": "A04:2021", "title": "不安全设计",
        "patterns": [
            (re.compile(r'debug\s*=\s*(True|true|1)'), "调试模式开启", "MEDIUM"),
            (re.compile(r'DEBUG\s*=\s*(True|true|1)'), "调试模式开启", "MEDIUM"),
        ]
    },
    # A05:2021 - 安全配置错误
    {
        "id": "A05:2021", "title": "安全配置错误",
        "patterns": [
            (re.compile(r'ALLOWED_HOSTS\s*=\s*\[\s*["\']\*["\']'), "允许任意HOST", "HIGH"),
            (re.compile(r'CORS_ORIGIN_ALLOW_ALL\s*=\s*True'), "CORS允许所有来源", "HIGH"),
        ]
    },
    # A07:2021 - 身份验证失败
    {
        "id": "A07:2021", "title": "身份验证失败",
        "patterns": [
            (re.compile(r'JWT_SECRET\s*=\s*["\'][^"\']{1,10}["\']'), "JWT密钥过短(<10字符)", "CRITICAL"),
            (re.compile(r'SESSION_TIMEOUT\s*=\s*(0|None|false)'), "会话永不过期", "MEDIUM"),
        ]
    },
]

EXCLUDE_DIRS = {'node_modules', '.git', '__pycache__', '.venv', 'venv', 'dist', 'build', '.next'}


def scan_directory(target: Path) -> List[OwaspFinding]:
    findings = []
    for file_path in target.rglob('*'):
        if not file_path.is_file():
            continue
        if file_path.suffix in {'.svg', '.png', '.jpg', '.ico', '.lock', '.woff'}:
            continue

        # Check exclusion
        parts = set(str(file_path).replace('\\', '/').split('/'))
        if parts & EXCLUDE_DIRS:
            continue

        try:
            content = file_path.read_text(encoding='utf-8', errors='ignore')
        except Exception:
            continue

        for check in CHECKS:
            for pattern, desc, severity in check["patterns"]:
                for line_no, line in enumerate(content.split('\n'), 1):
                    if pattern.search(line):
                        findings.append(OwaspFinding(
                            owasp_id=check["id"],
                            title=check["title"],
                            severity=severity,
                            file_path=str(file_path),
                            line=line_no,
                            description=desc,
                        ))
    return findings


def main():
    parser = argparse.ArgumentParser(description="OWASP Top 10 合规检查")
    parser.add_argument('target', help='项目目录')
    parser.add_argument('--format', choices=['table', 'json'], default='table')
    args = parser.parse_args()

    target = Path(args.target)
    if not target.exists():
        print(f"错误: 目录不存在", file=sys.stderr)
        sys.exit(1)

    findings = scan_directory(target)
    critical = sum(1 for f in findings if f.severity == "CRITICAL")

    if args.format == 'json':
        print(json.dumps({
            "total": len(findings),
            "critical": critical,
            "findings": [asdict(f) for f in findings]
        }, ensure_ascii=False, indent=2))
    else:
        if not findings:
            print("✅ OWASP Top 10 检查通过")
        else:
            print(f"🔍 OWASP 检查: {len(findings)} 个问题 ({critical} CRITICAL)\n")
            by_category = {}
            for f in findings:
                by_category.setdefault(f.owasp_id, []).append(f)
            for cat, items in by_category.items():
                print(f"  [{cat}] {items[0].title}: {len(items)} 处")
            print()
            for f in findings[:20]:
                print(f"  {'🔴' if f.severity == 'CRITICAL' else '🟠'} {f.file_path}:{f.line} - {f.description}")

    sys.exit(2 if critical > 0 else 0)


if __name__ == '__main__':
    main()
