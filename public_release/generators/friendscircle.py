"""朋友圈文案生成器"""
from datetime import datetime
from style_analyzer import get_style


def generate_friendscircle(project_info):
    style = get_style('friendscircle')
    name = project_info['name']
    desc = project_info['description']
    features = project_info['features']
    now = datetime.now()

    # 计算周数
    first_day = now.replace(day=1)
    week = (now.day + first_day.weekday()) // 7 + 1

    lines = []
    date_line = style['date_format'].format(year=now.year, month=now.month, week=week)
    lines.append(date_line)

    if desc:
        lines.append(desc)
    elif features:
        lines.append(f'完成{name}，{features[0]}')

    if len(features) > 1:
        lines.append(f'亮点：{"、".join(features[1:3])}')

    return '\n'.join(lines)
