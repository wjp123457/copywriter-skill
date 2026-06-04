"""闲鱼文案生成器"""
from style_analyzer import get_style


def generate_xianyu(project_info):
    """生成闲鱼风格文案"""
    style = get_style('xianyu')
    name = project_info['name']
    desc = project_info['description']
    features = project_info['features']
    tech_stack = project_info['tech_stack']
    env = project_info['env']
    use_cases = project_info['use_cases']

    lines = []

    # 标题
    lines.append(name)

    # 描述
    if desc:
        lines.append(desc)

    # 核心功能
    if features:
        func_text = '、'.join(features[:6])
        lines.append(f'功能：{func_text}。')

    # 技术栈/环境
    if env:
        lines.append(f'运行环境：{env}')

    # 安全说明
    if tech_stack and 'EXE打包' in tech_stack:
        lines.append('单文件EXE，下载即用，无需安装环境。')

    # 适用人群
    if use_cases:
        lines.append(f'适合{"、".join(use_cases)}方面有需求的用户。')

    # 结尾
    lines.append('几块钱发网盘链接。')
    lines.append(style['closing_tip'])

    return '\n'.join(lines)
