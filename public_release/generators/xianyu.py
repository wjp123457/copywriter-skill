"""闲鱼文案生成器"""
from style_analyzer import get_style


def generate_xianyu(project_info):
    style = get_style('xianyu')
    name = project_info['name']
    desc = project_info['description']
    features = project_info['features']
    env = project_info['env']
    use_cases = project_info['use_cases']

    lines = []

    # 标题
    lines.append(name)

    # 描述
    if desc:
        lines.append(desc)

    # 功能
    if features:
        lines.append(f'功能：{"、".join(features[:6])}。')

    # 环境
    if env:
        lines.append(f'运行环境：{env}')

    # 适用人群
    if use_cases:
        lines.append(f'适合{"、".join(use_cases)}方面有需求的用户。')

    # 结尾
    lines.append(style['closing_price_hint'])
    lines.append(style['closing_tip'])

    return '\n'.join(lines)
