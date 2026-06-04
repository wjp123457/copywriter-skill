"""项目信息扫描模块 - 从源码和文档中提取软件项目信息"""
import os
import re
import json


# 支持的文件扩展名
CODE_EXTS = {'.py', '.js', '.ts', '.java', '.c', '.cpp', '.h', '.go', '.rs', '.rb', '.php', '.swift', '.kt'}
DOC_EXTS = {'.md', '.txt', '.rst', '.doc', '.docx'}
CONFIG_EXTS = {'.json', '.yaml', '.yml', '.toml', '.ini', '.cfg'}
SCAN_EXTS = CODE_EXTS | DOC_EXTS | CONFIG_EXTS

# 跳过的目录
SKIP_DIRS = {'.git', '__pycache__', 'node_modules', '.venv', 'venv', '.idea', '.vscode', 'dist', 'build', '.eggs', 'egg-info', 'output', 'styles', 'generators'}

# 文档文件名优先级
DOC_FILENAMES = ['README.md', 'README.txt', 'README.rst', 'readme.md', '说明.txt', '说明文档.txt', '使用说明.txt', '介绍.txt', 'description.txt']


def scan_project(project_dir):
    """扫描项目目录，提取项目信息"""
    project_dir = os.path.abspath(project_dir)
    if not os.path.isdir(project_dir):
        raise FileNotFoundError(f"目录不存在: {project_dir}")

    info = {
        'name': _extract_name(project_dir),
        'description': '',
        'features': [],
        'tech_stack': [],
        'use_cases': [],
        'env': '',
        'files_scanned': [],
        'raw_texts': [],
    }

    # 扫描所有文件
    for root, dirs, files in os.walk(project_dir):
        dirs[:] = [d for d in dirs if d not in SKIP_DIRS]
        for fname in files:
            fpath = os.path.join(root, fname)
            ext = os.path.splitext(fname)[1].lower()
            if ext in SCAN_EXTS:
                info['files_scanned'].append(fpath)
                content = _read_file(fpath)
                if content:
                    info['raw_texts'].append((fname, content))

    # 提取各字段
    info['description'] = _extract_description(info['raw_texts'], project_dir)
    info['features'] = _extract_features(info['raw_texts'])
    info['tech_stack'] = _extract_tech_stack(info['raw_texts'], project_dir)
    info['use_cases'] = _extract_use_cases(info['raw_texts'])
    info['env'] = _extract_env(info['raw_texts'], project_dir)

    return info


def _extract_name(project_dir):
    """从目录名提取软件名"""
    dirname = os.path.basename(project_dir)
    # 去掉常见前缀数字和分隔符
    name = re.sub(r'^\d+[、._\-\s]*', '', dirname)
    # 去掉"已完成"等无关前缀
    for prefix in ['已完成', '项目', '软件', '工具']:
        if name.startswith(prefix):
            name = name[len(prefix):].lstrip('、._- ')
    return name.strip() or dirname


def _read_file(fpath):
    """安全读取文件内容"""
    ext = os.path.splitext(fpath)[1].lower()
    if ext == '.docx':
        return _read_docx(fpath)
    try:
        with open(fpath, 'r', encoding='utf-8', errors='ignore') as f:
            return f.read()
    except Exception:
        return None


def _read_docx(fpath):
    """读取 docx 文件"""
    try:
        from docx import Document
        doc = Document(fpath)
        return '\n'.join(p.text for p in doc.paragraphs if p.text.strip())
    except Exception:
        return None


def _extract_description(raw_texts, project_dir):
    """提取项目描述"""
    # 优先从 README 提取
    for fname, content in raw_texts:
        if fname.lower().startswith('readme'):
            lines = content.split('\n')
            desc_lines = []
            for line in lines:
                line = line.strip()
                if not line:
                    if desc_lines:
                        break
                    continue
                if line.startswith('#'):
                    continue
                desc_lines.append(line)
            if desc_lines:
                return ' '.join(desc_lines[:3])

    # 从说明文档提取
    for fname, content in raw_texts:
        if any(kw in fname for kw in ['说明', '介绍', 'description']):
            lines = [l.strip() for l in content.split('\n') if l.strip() and not l.strip().startswith('#')]
            if lines:
                return ' '.join(lines[:3])

    # 从 main.py 的 docstring 提取（优先于其他模块）
    for fname, content in raw_texts:
        if fname in ('main.py', 'app.py', 'cli.py', '__main__.py'):
            match = re.search(r'"""(.*?)"""', content, re.DOTALL)
            if match:
                text = match.group(1).strip()
                desc_parts = []
                for line in text.split('\n'):
                    line = line.strip()
                    if line and not line.startswith('用法') and not line.startswith('Args') and len(line) > 5:
                        desc_parts.append(line)
                    if len(desc_parts) >= 2:
                        break
                if desc_parts:
                    return ' '.join(desc_parts)
            break

    # 从需求书/说明 txt 提取
    for fname, content in raw_texts:
        if '需求' in fname or '说明' in fname:
            lines = content.split('\n')
            for i, line in enumerate(lines):
                line = line.strip()
                if '简述' in line or '功能' in line:
                    # 取后面的非空行
                    desc_parts = []
                    for j in range(i + 1, min(i + 5, len(lines))):
                        next_line = lines[j].strip()
                        if next_line and not next_line.startswith(('二', '三', '四', '1', '2', '3')):
                            desc_parts.append(next_line)
                        elif desc_parts:
                            break
                    if desc_parts:
                        return ' '.join(desc_parts[:2])

    # 最后才从任意 .py 的 docstring 提取
    for fname, content in raw_texts:
        if fname.endswith('.py') and fname not in ('scanner.py', 'style_analyzer.py', 'exporter.py'):
            match = re.search(r'^"""(.+?)"""', content, re.DOTALL | re.MULTILINE)
            if match:
                text = match.group(1).strip().split('\n')[0]
                if len(text) > 10:
                    return text

    return ''


def _is_code_line(line):
    """判断是否为代码行（非自然语言）"""
    code_indicators = [
        lambda l: '(' in l and ')' in l and ('def ' in l or 'class ' in l or 'import ' in l),
        lambda l: l.startswith(('from ', 'import ', 'if ', 'for ', 'while ', 'return ', 'try:', 'except')),
        lambda l: 'sys.argv' in l or 'os.path' in l or 'self.' in l,
        lambda l: re.match(r'^[\w.]+\s*=\s*', l) and ('(' in l or '[' in l),
        lambda l: l.startswith(('#', '//', '/*', '*/', '<!--')),
        lambda l: len(l) > 2 and l[-1] in ('{', '}', ';', ':', ',') and not any('一' <= c <= '鿿' for c in l),
        lambda l: re.match(r"^\s*['\"]", l),
        lambda l: 'f"' in l or "f'" in l,
        lambda l: l.startswith('-') and not any('一' <= c <= '鿿' for c in l),
        lambda l: 'in sys.argv' in l or 'in results' in l,
        lambda l: re.match(r'^[-]\w+\]', l),  # -auto] type patterns
        lambda l: re.search(r"['\"][^'\"]*['\"]", l) and not any('一' <= c <= '鿿' for c in l),
        lambda l: l.count('(') > l.count(')') or l.count(')') > l.count('('),
        lambda l: '<' in l and '>' in l,  # HTML标签
        lambda l: '{{' in l or '}}' in l or '{' in l and '}' in l and len(l) < 60,  # 模板语法
    ]
    return any(check(line) for check in code_indicators)


def _extract_features(raw_texts):
    """提取功能列表 - 优先从文档文件提取"""
    features = []
    feature_patterns = [
        r'[功能特点特性核心]+[：:]\s*(.+)',
        r'[-•●]\s*(.{5,60})',
        r'\d+[.、）)]\s*(.{5,60})',
        r'[◆■□▪]\s*(.{5,60})',
        r'(?:支持|可以|能够|实现|提供)\s*(.{5,40})',
        r'[📊🧹📂✅💡🔍🎯⚡🚀💻🔧📱]\s*(.+)',
        r'(?:扫描|读取|提取|生成|导出|一键|自动)\s*(.{5,50})',
    ]

    # 优先处理文档文件
    doc_texts = [(f, c) for f, c in raw_texts if f.endswith(('.md', '.txt', '.rst'))]
    code_texts = [(f, c) for f, c in raw_texts if f.endswith(('.py', '.js', '.ts'))]

    for fname, content in doc_texts + code_texts:
        is_doc = fname.endswith(('.md', '.txt', '.rst'))
        for line in content.split('\n'):
            line = line.strip()
            if not line or len(line) < 5:
                continue
            # 跳过代码行（除非是文档文件）
            if not is_doc and _is_code_line(line):
                continue
            for pattern in feature_patterns:
                match = re.search(pattern, line)
                if match:
                    feat = match.group(1).strip()
                    # 清理可能的代码残留
                    if _is_code_line(feat):
                        continue
                    # 过滤 requirements.txt 条目
                    if re.match(r'^[\w\-]+\s*[>=<!\[]', feat):
                        continue
                    # 过滤以标点或虚词开头的片段
                    if feat and feat[0] in '的了是在有也都能会将就都不而把被让给对对于以及所以因为但是虽然如果除非或者，。；：、（）,.:;':
                        continue
                    # 过滤明显不完整的片段（至少要有中文字符）
                    chinese_count = sum(1 for c in feat if '一' <= c <= '鿿')
                    if chinese_count < 3:
                        continue
                    # 过滤纯英文短句（如 "Skill - 主入口"）
                    if chinese_count < 5 and len(feat) < 20:
                        continue
                    # 清理末尾标点
                    feat = feat.rstrip('；。；')
                    if 8 <= len(feat) <= 80 and feat not in features:
                        features.append(feat)
                    break

    # 后处理：去重、去子串
    features = _deduplicate_features(features)
    return features[:15]


def _deduplicate_features(features):
    """去重：去除被其他项包含的子串"""
    if not features:
        return features
    result = []
    for feat in features:
        # 检查是否被已有项包含
        is_sub = False
        for existing in result:
            if feat in existing or existing in feat:
                # 保留较长的那个
                if len(feat) > len(existing):
                    result.remove(existing)
                else:
                    is_sub = True
                break
        if not is_sub:
            result.append(feat)
    return result


def _extract_tech_stack(raw_texts, project_dir):
    """提取技术栈"""
    tech = set()
    # 标准库和内部模块（不计入技术栈）
    stdlib_modules = {
        'os', 'sys', 're', 'json', 'io', 'datetime', 'math', 'collections',
        'itertools', 'functools', 'pathlib', 'typing', 'abc', 'copy', 'hashlib',
        'logging', 'unittest', 'argparse', 'subprocess', 'threading', 'multiprocessing',
        'socket', 'http', 'urllib', 'email', 'html', 'xml', 'csv', 'sqlite3',
        'struct', 'base64', 'binascii', 'codecs', 'locale', 'time', 'calendar',
        'random', 'statistics', 'decimal', 'fractions', 'string', 'textwrap',
        'unicodedata', 'difflib', 'heapq', 'bisect', 'array', 'weakref',
        'types', 'enum', 'dataclasses', 'contextlib', 'operator', 'token',
        'scanner', 'style_analyzer', 'exporter', 'generators',
    }

    # 从 requirements.txt 提取
    for fname, content in raw_texts:
        if fname == 'requirements.txt':
            for line in content.split('\n'):
                line = line.strip()
                if line and not line.startswith('#'):
                    pkg = re.split(r'[>=<~!]', line)[0].strip()
                    if pkg:
                        tech.add(pkg)

    # 从 package.json 提取
    for fname, content in raw_texts:
        if fname == 'package.json':
            try:
                data = json.loads(content)
                for dep in list(data.get('dependencies', {}).keys()) + list(data.get('devDependencies', {}).keys()):
                    tech.add(dep)
            except json.JSONDecodeError:
                pass

    # 从 import 语句提取（只取第三方库）
    for fname, content in raw_texts:
        if fname.endswith('.py'):
            for match in re.finditer(r'^(?:from|import)\s+(\w+)', content, re.MULTILINE):
                pkg = match.group(1)
                if pkg not in stdlib_modules and not pkg.startswith('_'):
                    tech.add(pkg)

    # 从文件扩展名推断
    exts = {os.path.splitext(f)[1].lower() for f, _ in raw_texts}
    lang_map = {'.py': 'Python', '.js': 'JavaScript', '.ts': 'TypeScript', '.java': 'Java',
                '.c': 'C', '.cpp': 'C++', '.go': 'Go', '.rs': 'Rust', '.rb': 'Ruby', '.php': 'PHP'}
    for ext, lang in lang_map.items():
        if ext in exts:
            tech.add(lang)

    return list(tech)[:10]


def _extract_use_cases(raw_texts):
    """提取适用场景"""
    cases = []
    case_keywords = {
        '办公': ['办公', '文档', '表格', 'Excel', 'Word', 'PPT', '报告'],
        '开发': ['开发', '编程', '代码', 'IDE', '调试', '编译'],
        '运维': ['运维', '服务器', '部署', '监控', '日志'],
        '数据': ['数据', '采集', '爬虫', '分析', '统计', '数据库'],
        '设计': ['设计', '图片', '图标', 'ICO', '截图', 'P图'],
        '营销': ['营销', '推广', '引流', '获客', '客户'],
        '效率': ['效率', '自动化', '批量', '定时', '脚本', '工具'],
        '清理': ['清理', '磁盘', '空间', '垃圾', '缓存', '优化'],
        '备份': ['备份', '导出', '存档', '迁移', '恢复'],
        '工程': ['工程', '建筑', '招投标', '职称', '中建'],
    }

    all_text = ' '.join(content for _, content in raw_texts).lower()

    for case, keywords in case_keywords.items():
        for kw in keywords:
            if kw.lower() in all_text:
                cases.append(case)
                break

    return cases[:5]


def _extract_env(raw_texts, project_dir):
    """提取运行环境"""
    env_parts = []

    # 从文档文件检测 EXE 打包
    doc_texts = [(f, c) for f, c in raw_texts if f.endswith(('.md', '.txt', '.rst'))]
    for fname, content in doc_texts:
        if 'EXE' in content or 'exe' in content.lower():
            env_parts.append('Windows EXE 单文件')
            break

    # 检查 Python
    has_py = any(f.endswith('.py') for f, _ in raw_texts)
    has_req = any(f == 'requirements.txt' for f, _ in raw_texts)
    if has_py or has_req:
        env_parts.append('Python')

    # 检查 Node.js
    if any(f == 'package.json' for f, _ in raw_texts):
        env_parts.append('Node.js')

    # 检查 Streamlit（从 requirements 检测）
    for fname, content in raw_texts:
        if fname == 'requirements.txt' and 'streamlit' in content.lower():
            env_parts.append('Streamlit Web应用')
            break

    # 检查浏览器插件（从 manifest.json 检测）
    if any('manifest.json' in f for f, _ in raw_texts):
        env_parts.append('浏览器插件')

    return ' / '.join(env_parts) if env_parts else '本地运行'
