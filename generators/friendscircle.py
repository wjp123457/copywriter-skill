"""朋友圈文案生成器"""
from datetime import datetime
from style_analyzer import get_style


def generate_friendscircle(project_info):
    """生成朋友圈风格文案"""
    style = get_style('friendscircle')
    name = project_info['name']
    desc = project_info['description']
    features = project_info['features']

    lines = []
    now = datetime.now()

    # 日期和成果
    week_desc = f'{now.year}年{now.month}月第{(now.day + now.replace(day=1).weekday()) // 7 + 1}周成果'
    lines.append(week_desc)

    # 核心内容 - 一句话概括
    if desc:
        lines.append(desc)
    elif features:
        lines.append(f'完成{name}，主要功能：{features[0]}')

    # 补充亮点
    if len(features) > 1:
        lines.append(f'亮点：{"、".join(features[1:3])}')

    return '\n'.join(lines)
