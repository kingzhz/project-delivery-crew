#!/usr/bin/env python3
"""
项目脚手架生成器 — 从任务分解文档生成项目骨架 (目录+Docker+配置文件)

用法:
    python scaffold.py <task_list.md> --output <target_dir> [--template minimal|api|fullstack]
"""
import sys
import json
import argparse
import shutil
from pathlib import Path


TEMPLATES = {
    "minimal": {
        "dirs": ["src"],
        "files": {
            "package.json": r'''{
  "name": "project",
  "version": "1.0.0",
  "type": "module",
  "scripts": {
    "dev": "node src/index.js",
    "start": "node src/index.js"
  }
}
''',
            "src/index.js": "// Entry point\nconsole.log('Hello from minimal project');\n",
            ".gitignore": "node_modules/\ndist/\n.env\n*.log\n",
        }
    },
    "api": {
        "dirs": ["src/routes", "src/middleware", "src/services", "tests"],
        "files": {
            "package.json": r'''{
  "name": "api-server",
  "version": "1.0.0",
  "type": "module",
  "scripts": {
    "dev": "node --watch src/index.js",
    "start": "node src/index.js",
    "test": "node --test tests/"
  },
  "dependencies": {
    "express": "^4.18.0"
  }
}
''',
            "src/index.js": "// API Entry Point\nconsole.log('API server ready');\n",
            "src/routes/.gitkeep": "",
            "src/middleware/.gitkeep": "",
            "src/services/.gitkeep": "",
            "tests/.gitkeep": "",
            ".gitignore": "node_modules/\ndist/\n.env\n*.log\ncoverage/\n",
            ".env.example": "# 环境变量配置\nPORT=3000\nNODE_ENV=development\n",
        }
    },
    "fullstack": {
        "dirs": ["client/src", "client/public", "server/src/routes", "server/src/services", "shared", "tests"],
        "files": {
            "package.json": r'''{
  "name": "fullstack-app",
  "version": "1.0.0",
  "private": true,
  "scripts": {
    "dev": "concurrently \"npm run dev:server\" \"npm run dev:client\"",
    "dev:server": "node --watch server/src/index.js",
    "dev:client": "cd client && npm run dev",
    "build": "cd client && npm run build",
    "start": "node server/src/index.js"
  }
}
''',
            "server/src/index.js": "// Server Entry Point\nconsole.log('Server ready');\n",
            "server/src/routes/.gitkeep": "",
            "server/src/services/.gitkeep": "",
            "client/src/.gitkeep": "// Client code here\n",
            "client/public/.gitkeep": "",
            "tests/.gitkeep": "",
            ".gitignore": "node_modules/\ndist/\nbuild/\n.env\n*.log\ncoverage/\n",
            ".env.example": "PORT=3000\nNODE_ENV=development\nDATABASE_URL=sqlite://./data.db\n",
        }
    },
}


def create_scaffold(template_name: str, target_dir: Path, project_name: str):
    template = TEMPLATES.get(template_name, TEMPLATES["minimal"])

    # Create directories
    for d in template["dirs"]:
        (target_dir / d).mkdir(parents=True, exist_ok=True)

    # Create files
    for path, content in template["files"].items():
        file_path = target_dir / path
        file_path.parent.mkdir(parents=True, exist_ok=True)
        if content and project_name and path == "package.json":
            content = content.replace('"project"', f'"{project_name}"')
            content = content.replace('"api-server"', f'"{project_name}"')
            content = content.replace('"fullstack-app"', f'"{project_name}"')
        file_path.write_text(content.lstrip('\n'), encoding='utf-8')

    print(f"✅ 已生成 [{template_name}] 模板到: {target_dir}")
    for d in template["dirs"]:
        print(f"  📁 {d}/")
    for f in template["files"]:
        print(f"  📄 {f}")


def main():
    parser = argparse.ArgumentParser(description="项目脚手架生成器")
    parser.add_argument('task_list', help='任务文档路径 (未使用，未来扩展)')
    parser.add_argument('--output', required=True, help='输出目录')
    parser.add_argument('--template', choices=['minimal', 'api', 'fullstack'], default='minimal')
    parser.add_argument('--name', default='my-project', help='项目名称')
    args = parser.parse_args()

    target = Path(args.output)
    if target.exists() and any(target.iterdir()):
        print(f"⚠️ 目录 {args.output} 非空，终止", file=sys.stderr)
        sys.exit(1)

    create_scaffold(args.template, target, args.name)


if __name__ == '__main__':
    main()
