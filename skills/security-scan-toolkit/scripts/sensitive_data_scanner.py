#!/usr/bin/env python3
"""
敏感数据扫描器 — 检测源代码中的敏感信息泄露

用法:
    python sensitive_data_scanner.py <target_dir> [--format json|table] [--exclude <dirs>]

输出: 按严重程度分级的问题清单
"""
import re
import sys
import json
import argparse
from pathlib import Path
from dataclasses import dataclass, asdict
from typing import List, Optional

@dataclass
class Finding:
    severity: str       # CRITICAL | HIGH | MEDIUM | LOW
    file_path: str
    line: int
    match_type: str
    snippet: str

# 敏感信息匹配规则: (pattern, type, severity)
RULES = [
    # API Keys
    (re.compile(r'api[_-]?key\s*[:=]\s*["\'][A-Za-z0-9_\-]{10,}["\']', re.I), "API Key (代码中)", "CRITICAL"),
    (re.compile(r'secret\s*[:=]\s*["\'][A-Za-z0-9_\-+/=]{10,}["\']', re.I), "Secret (代码中)", "CRITICAL"),
    (re.compile(r'token\s*[:=]\s*["\'][A-Za-z0-9_\-.]{10,}["\']', re.I), "Token (代码中)", "CRITICAL"),

    # Passwords
    (re.compile(r'password\s*[:=]\s*["\'][^"\' ]{1,}["\']', re.I), "密码硬编码", "CRITICAL"),
    (re.compile(r'passwd\s*[:=]\s*["\'][^"\' ]{1,}["\']', re.I), "密码硬编码", "CRITICAL"),

    # Private Keys
    (re.compile(r'-----BEGIN (RSA|EC|DSA|OPENSSH) PRIVATE KEY-----'), "私钥泄露", "CRITICAL"),

    # Database URLs with credentials
    (re.compile(r'(mongodb|mysql|postgresql|redis)://[^:]+:[^@]+@', re.I), "数据库连接含密码", "HIGH"),

    # JWT / Bearer tokens in comments
    (re.compile(r'(eyJ[A-Za-z0-9_\-]{10,}\.[A-Za-z0-9_\-]{10,}\.[A-Za-z0-9_\-]{10,})'), "JWT Token (疑似)", "HIGH"),

    # AWS / Cloud credentials
    (re.compile(r'AKIA[0-9A-Z]{16}'), "AWS Access Key", "CRITICAL"),
    (re.compile(r'(sk-[a-zA-Z0-9]{20,})'), "Stripe/Auth Key", "HIGH"),

    # IP / internal URLs (medium sensitivity)
    (re.compile(r'10\.\d{1,3}\.\d{1,3}\.\d{1,3}'), "内网IP", "LOW"),
    (re.compile(r'192\.168\.\d{1,3}\.\d{1,3}'), "内网IP", "LOW"),
]

EXCLUDE_PATTERNS = [
    'node_modules', '.git', '__pycache__', '.venv', 'venv',
    'dist', 'build', '.next', '.nuxt', '.cache', '*.min.js',
    '*.lock', '*.log', '*.svg', '*.png', '*.jpg', '*.ico',
]


def should_exclude(file_path: Path, extra_excludes: List[str]) -> bool:
    path_str = str(file_path).replace('\\', '/')
    for pattern in EXCLUDE_PATTERNS + extra_excludes:
        if pattern.replace('\\', '/') in path_str:
            return True
    return False


def scan_file(file_path: Path) -> List[Finding]:
    findings = []
    try:
        content = file_path.read_text(encoding='utf-8', errors='ignore')
    except Exception:
        return findings

    for line_no, line in enumerate(content.split('\n'), 1):
        for pattern, match_type, severity in RULES:
            match = pattern.search(line)
            if match:
                snippet = line.strip()[:120]
                findings.append(Finding(
                    severity=severity,
                    file_path=str(file_path),
                    line=line_no,
                    match_type=match_type,
                    snippet=snippet,
                ))
    return findings


def scan_directory(target: Path, extra_excludes: List[str]) -> List[Finding]:
    all_findings = []
    for file_path in target.rglob('*'):
        if not file_path.is_file():
            continue
        if should_exclude(file_path, extra_excludes):
            continue
        # Only scan text files
        if file_path.suffix in {'.svg', '.png', '.jpg', '.ico', '.woff', '.ttf', '.eot', '.lock'}:
            continue
        all_findings.extend(scan_file(file_path))
    return all_findings


def format_table(findings: List[Finding]) -> str:
    if not findings:
        return "✅ 未发现敏感信息泄露"
    lines = []
    colors = {"CRITICAL": "🔴", "HIGH": "🟠", "MEDIUM": "🟡", "LOW": "⚪"}
    for f in sorted(findings, key=lambda x: ["CRITICAL","HIGH","MEDIUM","LOW"].index(x.severity)):
        lines.append(f"{colors.get(f.severity, '?')} [{f.severity}] {f.match_type}")
        lines.append(f"   文件: {f.file_path}:{f.line}")
        lines.append(f"   内容: {f.snippet}")
        lines.append("")
    return '\n'.join(lines)


def main():
    parser = argparse.ArgumentParser(description="敏感数据扫描器")
    parser.add_argument('target', help='目标目录路径')
    parser.add_argument('--format', choices=['table', 'json'], default='table')
    parser.add_argument('--exclude', nargs='*', default=[], help='额外排除的目录名')
    args = parser.parse_args()

    target = Path(args.target)
    if not target.exists():
        print(f"错误: 目录不存在: {args.target}", file=sys.stderr)
        sys.exit(1)

    findings = scan_directory(target, args.exclude)

    critical = sum(1 for f in findings if f.severity == "CRITICAL")
    high = sum(1 for f in findings if f.severity == "HIGH")

    if args.format == 'json':
        print(json.dumps({
            "total": len(findings),
            "critical": critical,
            "high": high,
            "findings": [asdict(f) for f in findings]
        }, ensure_ascii=False, indent=2))
    else:
        print(f"🔍 扫描完成: {len(findings)} 个问题 ({critical} CRITICAL, {high} HIGH)\n")
        print(format_table(findings))

    if critical > 0:
        sys.exit(2)  # exit code 2 = 有严重问题
    elif high > 0:
        sys.exit(1)
    else:
        sys.exit(0)


if __name__ == '__main__':
    main()
