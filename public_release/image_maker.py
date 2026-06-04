"""
宣传图生成器 - 大字版，适合小红书/闲鱼封面
"""
import os
from html2image import Html2Image


def make_promo_images(project_info, output_dir):
    """生成宣传封面图（1~2张），小红书和闲鱼共用
    Returns: [图1路径, 图2路径或None]
    """
    name = project_info['name']
    desc = project_info['description'] or ''
    features = project_info['features'] or []
    env = project_info['env'] or '本地运行'

    # 清理简介
    intro = desc.strip()
    if len(intro) < 15:
        intro = '{name}，自动读取项目文件提取信息，一键生成多平台推广文案。'

    # 提取功能卖点（短词）
    sell_keywords = _extract_keywords(features)

    # 图1：产品总览
    html1 = _build_overview(name, intro, sell_keywords, env)

    os.makedirs(output_dir, exist_ok=True)
    safe = _safe_name(name)
    path1 = os.path.join(output_dir, f'{safe}_宣传图.png')
    _html_to_png(html1, 1200, 800, path1)

    result = [path1]

    # 图2：功能详情（功能多时生成第二张）
    if len(features) > 3:
        html2 = _build_detail(name, features, env)
        path2 = os.path.join(output_dir, f'{safe}_宣传图2.png')
        _html_to_png(html2, 1200, 800, path2)
        result.append(path2)

    return tuple(result)


def _extract_keywords(features):
    """提取 3 个短关键词"""
    text = ' '.join(features or [])
    candidates = [
        ('自动', '自动提取'), ('一键', '一键生成'), ('批量', '批量处理'),
        ('导出', '多格式导出'), ('搜索', '智能搜索'), ('采集', '数据采集'),
        ('清理', '深度清理'), ('备份', '数据备份'), ('推送', '定时推送'),
        ('生成', '智能生成'), ('扫描', '智能扫描'),
    ]
    result = []
    for kw, label in candidates:
        if kw in text and label not in result:
            result.append(label)
        if len(result) >= 3:
            return result
    while len(result) < 3:
        fallbacks = ['安全可靠', '即装即用', '高效省时']
        for fb in fallbacks:
            if fb not in result:
                result.append(fb)
                break
    return result[:3]


def _build_overview(name, intro, keywords, env):
    """图1 - 产品总览，大字吸睛"""
    kw_html = ''.join(f'<span class="kw">{k}</span>' for k in keywords[:3])

    return f'''<!DOCTYPE html>
<html><head><meta charset="UTF-8">
<style>
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1200px;height:800px;font-family:-apple-system,"Microsoft YaHei","PingFang SC",sans-serif;background:#fff;display:flex;align-items:center;justify-content:center}}
.card{{width:1060px;height:700px;display:flex;flex-direction:column;justify-content:center;padding:60px 80px;border-radius:0}}
.tagline{{font-size:22px;color:#1a73e8;font-weight:700;letter-spacing:4px;margin-bottom:24px;text-transform:uppercase}}
h1{{font-size:58px;font-weight:900;color:#111;line-height:1.25;margin-bottom:28px;letter-spacing:2px}}
.desc{{font-size:26px;color:#444;line-height:1.8;margin-bottom:48px;max-width:900px}}
.kw-row{{display:flex;gap:20px;margin-bottom:48px}}
.kw{{font-size:32px;font-weight:800;color:#1a73e8;padding:16px 32px;background:#f0f5ff;border-radius:12px;letter-spacing:1px}}
.footer{{font-size:18px;color:#999;border-top:1px solid #eee;padding-top:24px;display:flex;gap:40px}}
.footer span{{color:#1a73e8;font-weight:600}}
</style></head>
<body>
<div class="card">
<div class="tagline">新工具上线</div>
<h1>{name}</h1>
<div class="desc">{intro}</div>
<div class="kw-row">{kw_html}</div>
<div class="footer">
  <div>运行环境：<span>{env}</span></div>
  <div>即装即用 · 无需配置</div>
</div>
</div>
</body></html>'''


def _build_detail(name, features, env):
    """图2 - 功能详情，列出具体功能"""
    feat_html = ''
    for i, f in enumerate(features[:8]):
        f = f.strip().rstrip('；。')
        if len(f) > 5:
            feat_html += f'<div class="feat"><span class="n">{i+1:02d}</span>{f}</div>'

    return f'''<!DOCTYPE html>
<html><head><meta charset="UTF-8">
<style>
*{{margin:0;padding:0;box-sizing:border-box}}
body{{width:1200px;height:800px;font-family:-apple-system,"Microsoft YaHei","PingFang SC",sans-serif;background:#fff;display:flex;align-items:center;justify-content:center}}
.card{{width:1060px;height:700px;display:flex;flex-direction:column;justify-content:center;padding:60px 80px}}
.tagline{{font-size:22px;color:#1a73e8;font-weight:700;letter-spacing:4px;margin-bottom:16px}}
h1{{font-size:50px;font-weight:900;color:#111;line-height:1.3;margin-bottom:36px;letter-spacing:2px}}
h1 span{{font-size:26px;font-weight:400;color:#666;margin-left:16px}}
.features{{display:flex;flex-direction:column;gap:18px}}
.feat{{display:flex;align-items:center;gap:20px;font-size:26px;color:#333;font-weight:600}}
.feat .n{{width:48px;height:48px;border-radius:10px;background:#f0f5ff;color:#1a73e8;font-size:20px;font-weight:800;display:flex;align-items:center;justify-content:center;flex-shrink:0}}
.foot{{margin-top:60px;font-size:18px;color:#999;border-top:1px solid #eee;padding-top:24px}}
.foot span{{color:#1a73e8;font-weight:600}}
</style></head>
<body>
<div class="card">
<div class="tagline">功能一览</div>
<h1>{name}<span>核心功能</span></h1>
<div class="features">{feat_html}</div>
<div class="foot">运行环境：<span>{env}</span></div>
</div>
</body></html>'''


def _safe_name(name):
    illegal = '<>:"/\\|?*'
    for ch in illegal:
        name = name.replace(ch, '_')
    return name[:30].strip() or 'output'


def _html_to_png(html_content, width, height, output_path):
    edge_path = r'C:\Program Files (x86)\Microsoft\Edge\Application\msedge.exe'
    if not os.path.exists(edge_path):
        edge_path = r'C:\Program Files\Microsoft\Edge\Application\msedge.exe'
    hti = Html2Image(output_path=os.path.dirname(output_path) or '.', size=(width, height),
                     browser_executable=edge_path)
    hti.screenshot(html_str=html_content, save_as=os.path.basename(output_path))
