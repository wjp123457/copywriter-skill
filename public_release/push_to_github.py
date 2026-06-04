"""
GitHub 自动推送模块
将项目代码和生成的文案推送到 GitHub

首次使用：在 GitHub 上创建仓库后，修改本文件顶部的 REPO_URL

用法：
  python push_to_github.py              # 推送
  python push_to_github.py "提交信息"    # 自定义提交信息
"""
import subprocess
import sys
import os

# ============================================================
# 改成你的 GitHub 仓库地址
# ============================================================
REPO_URL = 'https://github.com/你的用户名/你的仓库名.git'
BRANCH = 'main'

IGNORE_PATTERNS = [
    'output/',
    '__pycache__/',
    '*.pyc',
    '.git/',
]


def run(cmd, cwd=None):
    result = subprocess.run(cmd, shell=True, capture_output=True, text=True, cwd=cwd, encoding='utf-8')
    if result.returncode != 0 and 'already exists' not in result.stderr:
        print(f'[错误] {cmd}')
        print(result.stderr)
        return False
    return True


def init_repo(project_dir):
    if not os.path.isdir(os.path.join(project_dir, '.git')):
        print('初始化 Git 仓库...')
        if not run('git init', cwd=project_dir):
            return False

    gitignore_path = os.path.join(project_dir, '.gitignore')
    with open(gitignore_path, 'w', encoding='utf-8') as f:
        f.write('\n'.join(IGNORE_PATTERNS) + '\n')

    result = subprocess.run('git remote', shell=True, capture_output=True, text=True, cwd=project_dir)
    if 'origin' not in result.stdout:
        if REPO_URL == 'https://github.com/你的用户名/你的仓库名.git':
            print('请先修改 push_to_github.py 中的 REPO_URL 为你的仓库地址')
            return False
        print(f'关联远程仓库: {REPO_URL}')
        if not run(f'git remote add origin {REPO_URL}', cwd=project_dir):
            return False
    return True


def push(project_dir, message=None):
    if not message:
        message = '更新项目文件'

    if not run('git add -A', cwd=project_dir):
        return False

    result = subprocess.run('git status --porcelain', shell=True, capture_output=True, text=True, cwd=project_dir)
    if not result.stdout.strip():
        print('没有变更需要提交')
        return True

    if not run(f'git commit -m "{message}"', cwd=project_dir):
        return False

    print('推送到 GitHub...')
    if not run(f'git push -u origin {BRANCH}', cwd=project_dir):
        if not run(f'git push -u origin {BRANCH} --force', cwd=project_dir):
            return False

    print('推送成功！')
    return True


def main():
    project_dir = os.path.dirname(os.path.abspath(__file__))
    message = sys.argv[1] if len(sys.argv) > 1 else None

    if not init_repo(project_dir):
        print('仓库初始化失败')
        sys.exit(1)

    if not push(project_dir, message):
        print('推送失败')
        sys.exit(1)


if __name__ == '__main__':
    main()
