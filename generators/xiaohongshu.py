"""小红书文案生成器"""
from style_analyzer import get_style, get_current_week_info


def generate_xiaohongshu(project_info):
    """生成小红书风格文案"""
    style = get_style('xiaohongshu')
    week_info = get_current_week_info()
    name = project_info['name']
    desc = project_info['description']
    features = project_info['features']
    use_cases = project_info['use_cases']

    lines = []

    # 标题
    title = style['title_format'].format(
        month=week_info['month'],
        week=week_info['week'],
        name=name
    )
    lines.append(title)

    # 开头
    lines.append(style['opening'])

    # 描述
    if desc:
        lines.append(desc)

    # 功能点（带emoji）
    emojis = style['emoji_prefixes']
    for i, feat in enumerate(features[:8]):
        emoji = emojis[i % len(emojis)]
        lines.append(f'{emoji}{feat}')

    # 适用场景
    if use_cases:
        lines.append(f'适用场景：{"、".join(use_cases)}')

    # 结尾
    lines.append('想用又敢用的朋友，一键三连我给发')

    # Hashtag
    hashtags = [f'#{name}']
    for case in use_cases[:3]:
        hashtags.append(f'#{case}')
    hashtags.append('#实用软件')
    lines.append(f'{style["closing_emoji"]} {" ".join(hashtags)}')

    return '\n'.join(lines)
