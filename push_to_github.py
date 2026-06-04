"""
GitHub 自动推送模块
将项目代码和生成的文案推送到 GitHub 仓库

用法：
  python push_to_github.py              # 首次：初始化仓库并推送
  python push_to_github.py "提交信息"    # 自定义提交信息推送
"""
import subprocess
import sys
import os


REPO_URL = 'https://github.com/wjp123457/文案生成skill.git'
BRANCH = 'main'

# 不上传的文件/目录
IGNORE_PATTERNS = [
    'output/',
    '__pycache__/',
    '*.pyc',
    '.git/',
    'styles/*.txt',  # 历史样本不上传
]


def run(cmd, cwd=None):
    """执行命令并返回结果"""
    result = subprocess.run(cmd, shell=True, capture_output=True, text=True, cwd=cwd, encoding='utf-8')
    if result.returncode != 0 and 'already exists' not in result.stderr:
        print(f'[错误] {cmd}')
        print(result.stderr)
        return False
    return True


def init_repo(project_dir):
    """初始化 Git 仓库并关联远程"""
    # 检查是否已有 .git
    if not os.path.isdir(os.path.join(project_dir, '.git')):
        print('初始化 Git 仓库...')
        if not run('git init', cwd=project_dir):
            return False

    # 创建 .gitignore
    gitignore_path = os.path.join(project_dir, '.gitignore')
    with open(gitignore_path, 'w', encoding='utf-8') as f:
        f.write('\n'.join(IGNORE_PATTERNS) + '\n')
    print('已创建 .gitignore')

    # 检查远程是否已配置
    result = subprocess.run('git remote', shell=True, capture_output=True, text=True, cwd=project_dir)
    if 'origin' not in result.stdout:
        print(f'关联远程仓库: {REPO_URL}')
        if not run(f'git remote add origin {REPO_URL}', cwd=project_dir):
            return False
    else:
        print('远程仓库已配置')

    return True


def push(project_dir, message=None):
    """提交并推送"""
    if not message:
        message = '更新文案和项目文件'

    # add
    if not run('git add -A', cwd=project_dir):
        return False

    # commit
    result = subprocess.run('git status --porcelain', shell=True, capture_output=True, text=True, cwd=project_dir)
    if not result.stdout.strip():
        print('没有变更需要提交')
        return True

    if not run(f'git commit -m "{message}"', cwd=project_dir):
        return False

    # push
    print('推送到 GitHub...')
    if not run(f'git push -u origin {BRANCH}', cwd=project_dir):
        # 尝试 force push（首次可能需要）
        print('尝试强制推送...')
        if not run(f'git push -u origin {BRANCH} --force', cwd=project_dir):
            return False

    print(f'推送成功！仓库地址: https://github.com/wjp123457/文案生成skill')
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
