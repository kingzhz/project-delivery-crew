#!/usr/bin/env python3
"""
Docker 配置生成器 — 为项目自动生成 Dockerfile + docker-compose.yml

用法:
    python dockerize.py <project_dir> [--type node|python|static] [--port 3000]
"""
import sys
import argparse
from pathlib import Path


DOCKERFILE_TEMPLATES = {
    "node": '''# ---- Build Stage ----
FROM node:22-alpine AS builder
WORKDIR /app
COPY package*.json ./
RUN npm ci --only=production && npm cache clean --force

# ---- Run Stage ----
FROM node:22-alpine
WORKDIR /app
RUN addgroup -S app && adduser -S app -G app
COPY --from=builder /app/node_modules ./node_modules
COPY . .
RUN chown -R app:app /app
USER app
EXPOSE {port}
HEALTHCHECK --interval=30s --timeout=3s --start-period=5s --retries=3 \\
  CMD wget --no-verbose --tries=1 --spider http://localhost:{port}/health || exit 1
CMD ["node", "src/index.js"]
''',
    "python": '''FROM python:3.13-slim
WORKDIR /app
RUN groupadd -r app && useradd -r -g app app
COPY requirements.txt .
RUN pip install --no-cache-dir -r requirements.txt
COPY . .
RUN chown -R app:app /app
USER app
EXPOSE {port}
HEALTHCHECK --interval=30s --timeout=3s --start-period=5s --retries=3 \\
  CMD python -c "import urllib.request; urllib.request.urlopen('http://localhost:{port}/health')" || exit 1
CMD ["python", "app.py"]
''',
    "static": '''FROM nginx:alpine
COPY dist/ /usr/share/nginx/html/
COPY nginx.conf /etc/nginx/conf.d/default.conf
EXPOSE {port}
HEALTHCHECK --interval=30s --timeout=3s --retries=3 \\
  CMD wget --no-verbose --tries=1 --spider http://localhost:{port}/ || exit 1
CMD ["nginx", "-g", "daemon off;"]
''',
}

DOCKER_COMPOSE_TEMPLATE = '''version: "3.8"
services:
  app:
    build: .
    ports:
      - "{port}:{port}"
    environment:
      - NODE_ENV=production
      - PORT={port}
    restart: unless-stopped
    healthcheck:
      test: ["CMD", "wget", "--spider", "http://localhost:{port}/health"]
      interval: 30s
      timeout: 3s
      retries: 3
'''


def detect_type(project_dir: Path) -> str:
    """检测项目类型"""
    if (project_dir / 'package.json').exists():
        return 'node'
    if (project_dir / 'requirements.txt').exists() or (project_dir / 'pyproject.toml').exists():
        return 'python'
    if (project_dir / 'dist').exists() or (project_dir / 'build').exists():
        return 'static'
    return 'node'  # default


def main():
    parser = argparse.ArgumentParser(description="Docker 配置生成器")
    parser.add_argument('project_dir', help='项目目录')
    parser.add_argument('--type', choices=['node', 'python', 'static'], help='项目类型(自动检测)')
    parser.add_argument('--port', type=int, default=3000, help='暴露端口')
    args = parser.parse_args()

    project = Path(args.project_dir)
    if not project.exists():
        print(f"错误: {args.project_dir} 不存在", file=sys.stderr)
        sys.exit(1)

    proj_type = args.type or detect_type(project)

    # Generate Dockerfile
    dockerfile_content = DOCKERFILE_TEMPLATES[proj_type].format(port=args.port)
    dockerfile_path = project / 'Dockerfile'
    dockerfile_path.write_text(dockerfile_content, encoding='utf-8')
    print(f"✅ Dockerfile -> {dockerfile_path}")

    # Generate docker-compose.yml
    compose_content = DOCKER_COMPOSE_TEMPLATE.format(port=args.port)
    compose_path = project / 'docker-compose.yml'
    compose_path.write_text(compose_content, encoding='utf-8')
    print(f"✅ docker-compose.yml -> {compose_path}")

    # Generate .dockerignore
    dockerignore = project / '.dockerignore'
    dockerignore.write_text('node_modules/\n.git/\n.env\n*.log\ncoverage/\ndist/\n.cache/\n', encoding='utf-8')
    print(f"✅ .dockerignore -> {dockerignore}")

    print(f"\n📋 生成摘要:")
    print(f"   类型: {proj_type}")
    print(f"   端口: {args.port}")
    print(f"\n🚀 启动: docker-compose up -d")


if __name__ == '__main__':
    main()
