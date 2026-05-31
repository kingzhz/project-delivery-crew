#!/usr/bin/env python3
"""
交付汇总报告生成器 — 汇总所有阶段产出，生成统一交付报告

用法:
    python delivery_report.py <workspace_dir> [--output report.md]

自动扫描目录下的产物文件并生成汇总报告。
"""
import sys
import json
import argparse
from pathlib import Path
from datetime import datetime
from typing import List, Dict


def scan_artifacts(workspace: Path) -> Dict[str, List[Path]]:
    """扫描工作区产物"""
    artifacts = {
        "prd": [], "tasks": [], "ui": [], "code": [], "qa": [], "security": [], "standards": [], "deploy": []
    }
    
    # PRD 文档
    for name in ("prd.md", "PRD.md", "requirements.md", "需求文档.md", "方案.md"):
        p = workspace / name
        if p.exists():
            artifacts["prd"].append(p)

    # 任务分解
    for name in ("tasks.md", "任务分解.md", "task-list.md"):
        p = workspace / name
        if p.exists():
            artifacts["tasks"].append(p)

    # UI 方案
    ui_dir = workspace / "ui"
    if ui_dir.exists():
        artifacts["ui"].extend(ui_dir.glob("*.*"))

    # 代码文件 (实际项目代码在子目录)
    code_exts = {'.js', '.ts', '.jsx', '.tsx', '.py', '.go', '.rs', '.css', '.html', '.vue', '.json'}
    for ext in code_exts:
        artifacts["code"].extend(workspace.glob(f"src/**/*{ext}"))
        artifacts["code"].extend(workspace.glob(f"**/*{ext}"))

    # QA 报告
    for name in ("qa-report.md", "bug-report.md", "缺陷报告.md", "qa_report.json"):
        p = workspace / name
        if p.exists():
            artifacts["qa"].append(p)

    # 安全报告
    for name in ("security-report.md", "security_report.json", "安全报告.md"):
        p = workspace / name
        if p.exists():
            artifacts["security"].append(p)

    # 验收报告
    for name in ("standards-report.md", "standards_report.json", "验收标准报告.md"):
        p = workspace / name
        if p.exists():
            artifacts["standards"].append(p)

    # 部署文件
    for name in ("Dockerfile", "docker-compose.yml", ".env.example"):
        p = workspace / name
        if p.exists():
            artifacts["deploy"].append(p)

    return artifacts


def generate_report(workspace: Path, artifacts: Dict[str, List[Path]]) -> str:
    """生成 Markdown 报告"""
    now = datetime.now().strftime("%Y-%m-%d %H:%M")
    
    lines = [
        f"# 项目交付汇总报告",
        f"",
        f"**生成时间**: {now}",
        f"**工作区**: {workspace}",
        f"",
        f"---",
        f"",
        f"## 📊 交付概览",
        f"",
    ]

    # 各阶段状态
    stages = [
        ("需求分析", "prd", "PRD 需求文档"),
        ("任务分解", "tasks", "任务列表 + 依赖图"),
        ("UI 设计", "ui", "UI 设计方案"),
        ("代码实现", "code", "源代码文件"),
        ("缺陷扫描", "qa", "缺陷分析报告"),
        ("安全审查", "security", "安全审查报告"),
        ("标准检查", "standards", "验收标准报告"),
        ("部署就绪", "deploy", "Docker + 配置文件"),
    ]

    for name, key, desc in stages:
        items = artifacts[key]
        status = "✅" if items else "⏳"
        count = f"{len(items)} 个文件" if items else "未产出"
        lines.append(f"| {status} | {name} | {desc} | {count} |")

    lines.append(f"")
    lines.append(f"---")
    lines.append(f"")
    lines.append(f"## 📁 产物文件清单")
    lines.append(f"")

    for name, key, desc in stages:
        items = artifacts[key]
        if items:
            lines.append(f"### {name}")
            for f in sorted(items)[:20]:
                size = f.stat().st_size if f.exists() else 0
                lines.append(f"- `{f.relative_to(workspace)}` ({size/1024:.1f} KB)")
            if len(items) > 20:
                lines.append(f"- ... 及其他 {len(items) - 20} 个文件")
            lines.append("")

    total_files = sum(len(v) for v in artifacts.values())
    completed = sum(1 for v in artifacts.values() if v)
    
    lines.insert(6, f"| 指标 | 值 |")
    lines.insert(7, f"|------|-----|")
    lines.insert(8, f"| 阶段完成率 | {completed}/8 ({int(completed/8*100)}%) |")
    lines.insert(9, f"| 产物文件数 | {total_files} |")
    lines.insert(10, f"")

    return '\n'.join(lines)


def main():
    parser = argparse.ArgumentParser(description="交付汇总报告生成器")
    parser.add_argument('workspace', help='工作区目录')
    parser.add_argument('--output', '-o', help='输出文件路径 (默认: 终端)')
    args = parser.parse_args()

    workspace = Path(args.workspace)
    if not workspace.exists():
        print(f"错误: {args.workspace} 不存在", file=sys.stderr)
        sys.exit(1)

    artifacts = scan_artifacts(workspace)
    report = generate_report(workspace, artifacts)

    if args.output:
        out_path = Path(args.output)
        out_path.write_text(report, encoding='utf-8')
        print(f"✅ 报告已生成: {out_path}")
    else:
        print(report)


if __name__ == '__main__':
    main()
