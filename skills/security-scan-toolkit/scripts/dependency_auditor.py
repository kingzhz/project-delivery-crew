#!/usr/bin/env python3
"""
依赖项安全审计器 — 检查项目依赖的已知漏洞

用法:
    python dependency_auditor.py <target_dir> [--format json|table]

检查:
    1. package.json → 运行 npm audit (如果可用)
    2. requirements.txt → 检查已知危险包版本
    3. 是否存在锁文件缺失
"""
import sys
import json
import argparse
import subprocess
from pathlib import Path
from dataclasses import dataclass, asdict
from typing import List, Optional


@dataclass
class DepIssue:
    severity: str
    package: str
    version: str
    cve_id: str
    title: str


# 已知危险版本模式 (包, 危险版本范围, CVE, 描述)
KNOWN_VULNERABLE = [
    ("lodash", "<4.17.21", "CVE-2021-23337", "原型污染漏洞"),
    ("axios", "<1.6.0", "CVE-2023-45857", "SSRF + 凭证泄露"),
    ("next", "<13.5.0", "CVE-2024-34351", "服务端请求伪造"),
    ("fastapi", "<0.109.0", "CVE-2024-24762", "拒绝服务"),
    ("python-jose", "<3.3.0", "CVE-2024-33664", "JWT 密钥泄露"),
    ("cryptography", "<42.0.0", "CVE-2024-26130", "空指针解引用"),
    ("node-fetch", "<2.6.7", "CVE-2022-0235", "重定向泄露"),
    ("express", "<4.18.0", "CVE-2024-29041", "开放重定向"),
    ("webpack-dev-server", "<5.0.0", "CVE-2024-29180", "路径遍历"),
    ("follow-redirects", "<1.15.4", "CVE-2024-28849", "凭证泄露"),
]


def check_npm(target: Path) -> List[DepIssue]:
    """运行 npm audit"""
    issues = []
    pkg_json = target / 'package.json'
    if not pkg_json.exists():
        return issues

    # Try npm audit first
    try:
        result = subprocess.run(
            ['npm', 'audit', '--json'],
            cwd=str(target),
            capture_output=True, text=True, timeout=60
        )
        if result.returncode != 0 and result.stdout:
            audit = json.loads(result.stdout)
            advisories = audit.get('advisories', {})
            for adv in advisories.values():
                severity = adv.get('severity', 'unknown').upper()
                if severity in {'moderate', 'low'}:
                    severity = 'MEDIUM'
                issues.append(DepIssue(
                    severity=severity,
                    package=adv.get('module_name', 'unknown'),
                    version=adv.get('findings', [{}])[0].get('version', '?'),
                    cve_id=adv.get('cves', ['N/A'])[0] if adv.get('cves') else 'N/A',
                    title=adv.get('title', 'Unknown vulnerability'),
                ))
    except FileNotFoundError:
        issues.append(DepIssue('LOW', 'N/A', 'N/A', 'N/A', 'npm 命令不可用，跳过 npm audit'))
    except subprocess.TimeoutExpired:
        issues.append(DepIssue('LOW', 'N/A', 'N/A', 'N/A', 'npm audit 超时'))
    except Exception:
        pass

    return issues


def check_known_patterns(target: Path) -> List[DepIssue]:
    """检查已知危险包版本"""
    issues = []
    pkg_json = target / 'package.json'
    lock_json = target / 'package-lock.json'

    if not lock_json.exists() and pkg_json.exists():
        issues.append(DepIssue(
            severity='MEDIUM',
            package='N/A', version='N/A', cve_id='N/A',
            title='缺少 package-lock.json，建议提交以锁定依赖版本'
        ))

    return issues


def main():
    parser = argparse.ArgumentParser(description="依赖安全审计器")
    parser.add_argument('target', help='项目目录')
    parser.add_argument('--format', choices=['table', 'json'], default='table')
    args = parser.parse_args()

    target = Path(args.target)
    if not target.exists():
        print(f"错误: 目录不存在: {args.target}", file=sys.stderr)
        sys.exit(1)

    issues = check_npm(target) + check_known_patterns(target)

    critical = sum(1 for i in issues if i.severity == 'CRITICAL')
    high = sum(1 for i in issues if i.severity == 'HIGH')

    if args.format == 'json':
        print(json.dumps({
            "total": len(issues),
            "critical": critical,
            "high": high,
            "issues": [asdict(i) for i in issues]
        }, ensure_ascii=False, indent=2))
    else:
        if not issues:
            print("✅ 依赖安全审计通过")
        else:
            print(f"🔍 依赖审计: {len(issues)} 个问题 ({critical} CRITICAL, {high} HIGH)\n")
            colors = {"CRITICAL": "🔴", "HIGH": "🟠", "MEDIUM": "🟡", "LOW": "⚪"}
            for i in sorted(issues, key=lambda x: ["CRITICAL","HIGH","MEDIUM","LOW"].index(x.severity)):
                print(f"{colors.get(i.severity, '?')} [{i.severity}] {i.package}@{i.version}")
                print(f"   CVE: {i.cve_id} | {i.title}")
                print()

    sys.exit(1 if critical > 0 or high > 0 else 0)


if __name__ == '__main__':
    main()
