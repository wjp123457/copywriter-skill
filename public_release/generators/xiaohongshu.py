"""小红书文案生成器"""
from style_analyzer import get_style, get_current_week_info


def generate_xiaohongshu(project_info):
    style = get_style('xiaohongshu')
    week_info = get_current_week_info()
    name = project_info['name']
    desc = project_info['description']
    features = project_info['features']
    use_cases = project_info['use_cases']

    lines = []

    # 标题
    title = style['title_format'].format(name=name)
    lines.append(title)

    # 开头
    lines.append(style['opening'])

    # 描述
    if desc:
        lines.append(desc)

    # 功能点（带 emoji）
    emojis = style['emoji_prefixes']
    for i, feat in enumerate(features[:8]):
        lines.append(f'{emojis[i % len(emojis)]}{feat}')

    # 适用场景
    if use_cases:
        lines.append(f'适用场景：{"、".join(use_cases)}')

    # 结尾
    lines.append(style['closing'])

    # 标签
    hashtags = ' '.join(f'#{tag}' for tag in style['hashtag_suffix'].split())
    lines.append(hashtags)

    return '\n'.join(lines)
