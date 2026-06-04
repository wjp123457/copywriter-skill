"""Github README、HTML 展示页、图片 Prompt 生成器"""


def generate_github(project_info):
    """生成 Github README.md 文档"""
    name = project_info['name']
    desc = project_info['description']
    features = project_info['features']
    tech_stack = project_info['tech_stack']
    env = project_info['env']
    use_cases = project_info['use_cases']

    lines = []

    # 标题
    lines.append(f'# {name}')
    lines.append('')

    # 简介
    lines.append('## 简介')
    lines.append('')
    if desc:
        lines.append(desc)
    else:
        lines.append(f'{name} - 一个实用工具软件')
    lines.append('')

    # 功能特性
    if features:
        lines.append('## 功能特性')
        lines.append('')
        for feat in features:
            lines.append(f'- {feat}')
        lines.append('')

    # 技术栈
    if tech_stack:
        lines.append('## 技术栈')
        lines.append('')
        lines.append(' / '.join(tech_stack))
        lines.append('')

    # 运行环境
    if env:
        lines.append('## 运行环境')
        lines.append('')
        lines.append(env)
        lines.append('')

    # 使用说明
    lines.append('## 使用说明')
    lines.append('')
    if 'EXE打包' in tech_stack:
        lines.append('1. 下载 EXE 文件')
        lines.append('2. 双击运行，无需安装')
    elif 'Python' in tech_stack:
        lines.append('1. 安装依赖：`pip install -r requirements.txt`')
        lines.append('2. 运行：`python main.py`')
    elif 'Node.js' in tech_stack:
        lines.append('1. 安装依赖：`npm install`')
        lines.append('2. 运行：`npm start`')
    else:
        lines.append('1. 下载项目')
        lines.append('2. 按说明运行')
    lines.append('')

    # 适用场景
    if use_cases:
        lines.append('## 适用场景')
        lines.append('')
        for case in use_cases:
            lines.append(f'- {case}')
        lines.append('')

    # 许可证
    lines.append('## 许可证')
    lines.append('')
    lines.append('MIT License')
    lines.append('')

    return '\n'.join(lines)


def generate_html(project_info):
    """生成 HTML 展示页（亮色商务风）"""
    name = project_info['name']
    desc = project_info['description']
    features = project_info['features']
    tech_stack = project_info['tech_stack']
    env = project_info['env']
    use_cases = project_info['use_cases']

    # 功能列表 HTML
    features_html = ''
    if features:
        items = ''.join(f'<li>{f}</li>' for f in features)
        features_html = f'<section class="card"><h2>功能特性</h2><ul>{items}</ul></section>'

    # 技术栈标签
    tech_html = ''
    if tech_stack:
        tags = ''.join(f'<span class="tag">{t}</span>' for t in tech_stack)
        tech_html = f'<section class="card"><h2>技术栈</h2><div class="tags">{tags}</div></section>'

    # 适用场景
    cases_html = ''
    if use_cases:
        tags = ''.join(f'<span class="tag">{c}</span>' for c in use_cases)
        cases_html = f'<section class="card"><h2>适用场景</h2><div class="tags">{tags}</div></section>'

    # 安装说明
    install_steps = ''
    if 'EXE打包' in tech_stack:
        install_steps = '<li>下载 EXE 文件</li><li>双击运行，无需安装</li>'
    elif 'Python' in tech_stack:
        install_steps = '<li>安装依赖：<code>pip install -r requirements.txt</code></li><li>运行：<code>python main.py</code></li>'
    elif 'Node.js' in tech_stack:
        install_steps = '<li>安装依赖：<code>npm install</code></li><li>运行：<code>npm start</code></li>'
    else:
        install_steps = '<li>下载项目</li><li>按说明运行</li>'

    html = f'''<!DOCTYPE html>
<html lang="zh-CN">
<head>
<meta charset="UTF-8">
<meta name="viewport" content="width=device-width, initial-scale=1.0">
<title>{name}</title>
<style>
*{{margin:0;padding:0;box-sizing:border-box}}
body{{font-family:-apple-system,BlinkMacSystemFont,"Segoe UI",Roboto,"Helvetica Neue",Arial,sans-serif;background:#f6f8fa;color:#24292f;line-height:1.6}}
.hero{{text-align:center;padding:60px 20px 40px;background:linear-gradient(135deg,#ffffff 0%,#f0f6ff 100%);border-bottom:1px solid #d0d7de}}
.hero h1{{font-size:2.2em;color:#1a73e8;margin-bottom:12px}}
.hero p{{font-size:1.15em;color:#57606a;max-width:700px;margin:0 auto}}
.container{{max-width:860px;margin:0 auto;padding:30px 20px 60px}}
.card{{background:#ffffff;border:1px solid #d0d7de;border-radius:10px;padding:24px;margin-bottom:20px;box-shadow:0 1px 3px rgba(0,0,0,0.04)}}
.card h2{{color:#1a73e8;font-size:1.2em;margin-bottom:14px;padding-bottom:8px;border-bottom:1px solid #eaeef2}}
.card ul{{list-style:none;padding:0}}
.card li{{padding:6px 0;padding-left:22px;position:relative;color:#24292f}}
.card li::before{{content:"";position:absolute;left:0;top:14px;width:8px;height:8px;border-radius:50%;background:#1a73e8}}
.tags{{display:flex;flex-wrap:wrap;gap:8px}}
.tag{{background:#e8f0fe;color:#1a73e8;border:1px solid #c4daf0;border-radius:20px;padding:4px 14px;font-size:.9em}}
.install{{background:#ffffff;border:1px solid #d0d7de;border-radius:10px;padding:24px;margin-bottom:20px;box-shadow:0 1px 3px rgba(0,0,0,0.04)}}
.install h2{{color:#1a73e8;font-size:1.2em;margin-bottom:14px}}
.install ol{{padding-left:24px}}
.install li{{padding:6px 0;color:#24292f}}
.install code{{background:#f6f8fa;color:#0969da;padding:2px 8px;border-radius:4px;font-size:.95em;border:1px solid #eaeef2}}
.env-info{{color:#57606a;font-size:.95em;margin-top:6px}}
.footer{{text-align:center;padding:30px;color:#8b949e;font-size:.85em;border-top:1px solid #d0d7de}}
</style>
</head>
<body>
<div class="hero">
<h1>{name}</h1>
<p>{desc}</p>
</div>
<div class="container">
{features_html}
{tech_html}
<section class="install">
<h2>使用说明</h2>
<ol>{install_steps}</ol>
<div class="env-info">运行环境：{env}</div>
</section>
{cases_html}
</div>
<div class="footer">Auto-generated by 文案生成 Skill</div>
</body>
</html>'''

    return html


def generate_image_prompts(project_info):
    """生成小红书/闲鱼主图的 AI 绘图 Prompt"""
    name = project_info['name']
    desc = project_info['description']
    features = project_info['features']
    use_cases = project_info['use_cases']

    # 提取 3 个核心卖点（短词，适合图上大字展示）
    sell_points = []
    # 从功能中提取关键词短语
    keywords_map = {
        '自动': '自动提取', '一键': '一键生成', '批量': '批量处理',
        '导出': '多格式导出', '搜索': '智能搜索', '分析': '数据分析',
        '采集': '数据采集', '爬虫': '自动采集', '清理': '空间清理',
        '备份': '数据备份', '推送': '定时推送', '截图': '快速截图',
        '生成': '智能生成', '扫描': '智能扫描', '检测': '智能检测',
    }
    all_text = ' '.join(features) + ' ' + (desc or '')
    for kw, label in keywords_map.items():
        if kw in all_text and label not in sell_points:
            sell_points.append(label)
        if len(sell_points) >= 3:
            break
    # 补充通用卖点
    fallbacks = ['操作简便', '安全可靠', '高效实用', '无需安装', '免费开源']
    for fb in fallbacks:
        if len(sell_points) >= 3:
            break
        if fb not in sell_points:
            sell_points.append(fb)
    sell_points = sell_points[:3]
    sell_text = '｜'.join(sell_points)

    # 确定主色
    color_map = {
        '办公': '蓝', '开发': '蓝', '数据': '蓝',
        '设计': '绿', '清理': '绿', '效率': '绿',
        '营销': '橙', '工程': '橙',
    }
    main_color = '蓝'
    for case in (use_cases or []):
        if case in color_map:
            main_color = color_map[case]
            break

    # 简短描述（不超过 20 字）
    short_desc = desc[:20] if desc else f'{name} - 实用工具'

    prompt1 = f'''【图1 绘图 Prompt - 小红书封面 3:2 横版 1200x800px】
画布：1200x800px，3:2 横版
风格：简约商务扁平风，低饱和干净配色，白底浅渐变背景，高清写实图标风，光影柔和
布局：左侧放软件界面缩略截图（占画面 40%），右侧文字区（占画面 60%）
主体内容：
- 产品名称（大字加粗）：{name}
- 核心描述（中等字号）：{short_desc}
- 关键词文案（侧边大字）：{sell_text}
配色：主色{main_color}色系 + 白色辅色 + 浅灰文字
要求：文字加粗醒目，无水印，无杂乱贴纸，符合小红书种草封面审核规范
侧重：产品整体介绍，突出品牌感'''

    prompt2 = f'''【图2 绘图 Prompt - 闲鱼商品首图 16:9 横版 1280x720px】
画布：1280x720px，16:9 横版
风格：简约商务扁平风，低饱和干净配色，白底浅渐变背景，高清写实图标风，光影柔和
布局：左侧放软件功能界面截图（占画面 45%），右侧文字区（占画面 55%）
主体内容：
- 产品名称（标题加粗）：{name}
- 功能亮点（分点列出）：
  1. {sell_points[0] if len(sell_points) > 0 else '核心功能'}
  2. {sell_points[1] if len(sell_points) > 1 else '操作简便'}
  3. {sell_points[2] if len(sell_points) > 2 else '安全可靠'}
- 底部小字备注：运行环境 / 适用人群
配色：主色{main_color}色系 + 白色辅色 + 浅灰文字
要求：文字加粗醒目，无水印，无杂乱贴纸，符合闲鱼商品主图审核规范
侧重：功能细节展示，突出实用性'''

    return prompt1, prompt2
