#!/usr/bin/env python3
"""
工作流编排器 — 按 SOP 阶段依次运行所有检查和脚本

用法:
    python workflow_runner.py <workspace_dir> [--phases all|qa|security|full]

阶段:
    qa      → 代码异味 + 复杂度 + 数据流一致性
    security → 敏感数据 + 依赖审计 + OWASP
    full    → 全部阶段
"""
import sys
import subprocess
import argparse
import time
from pathlib import Path

SCRIPT_ROOT = Path(__file__).parent.parent / "skills"

PHASES = {
    "qa": {
        "defect-radar": [
            "scripts/code_smell_detector.py",
            "scripts/complexity_analyzer.py",
            "scripts/data_flow_checker.py",
        ],
    },
    "security": {
        "security-scan-toolkit": [
            "scripts/sensitive_data_scanner.py",
            "scripts/dependency_auditor.py",
            "scripts/owasp_checker.py",
        ],
    },
    "standards": {
        "acceptance-verifier": [
            "scripts/coverage_checker.py",
        ],
    }
}


def run_script(script_path: Path, target: str) -> tuple:
    """运行单个脚本，返回 (success, output)"""
    script = SCRIPT_ROOT / script_path
    if not script.exists():
        return False, f"脚本不存在: {script}"

    try:
        result = subprocess.run(
            [sys.executable, str(script), target],
            capture_output=True, text=True, timeout=120
        )
        return result.returncode == 0, result.stdout[-500:] + result.stderr[-200:]
    except subprocess.TimeoutExpired:
        return False, "脚本执行超时"
    except Exception as e:
        return False, str(e)


def main():
    parser = argparse.ArgumentParser(description="工作流编排器")
    parser.add_argument('workspace', help='工作区目录')
    parser.add_argument('--phases', choices=['qa', 'security', 'standards', 'full'], default='full')
    args = parser.parse_args()

    workspace = Path(args.workspace)
    if not workspace.exists():
        print(f"错误: {args.workspace} 不存在", file=sys.stderr)
        sys.exit(1)

    if args.phases == 'full':
        phases = PHASES
    else:
        phases = {args.phases: PHASES[args.phases]}

    print(f"🚀 工作流编排器启动")
    print(f"   工作区: {workspace}")
    print(f"   阶段: {', '.join(phases.keys())}")
    print()

    total_scripts = sum(len(scripts) for scripts in phases.values())
    passed = 0
    failed = 0

    for phase_name, skills in phases.items():
        print(f"━" * 50)
        print(f"📋 Phase: {phase_name}")
        print(f"━" * 50)

        for skill_name, scripts in skills.items():
            for script in scripts:
                name = script.split('/')[-1].replace('.py', '').replace('_', ' ').title()
                print(f"  ⚙️ 运行: {name}...", end=' ', flush=True)
                success, output = run_script(Path(skill_name) / script, str(workspace))
                if success:
                    print("✅")
                    passed += 1
                else:
                    print("❌")
                    failed += 1
                    print(f"      {output.strip()[:200]}")
        print()

    print(f"━" * 50)
    print(f"🏁 完成: {passed}/{total_scripts} 通过, {failed} 失败")
    sys.exit(1 if failed > 0 else 0)


if __name__ == '__main__':
    main()
