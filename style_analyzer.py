"""风格分析模块 - 管理历史文案样本和风格模板"""
import os

STYLES_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'styles')

# 小红书风格模板
XIAOHONGSHU_STYLE = {
    'title_format': '2026年{month}月第{week}周，{name}',
    'opening': '挑战每周研发一个软件',
    'emoji_prefixes': ['📊', '🧹', '📂', '✅', '💡', '🔍', '🎯', '⚡', '🚀', '💻', '🔧', '📱'],
    'hashtag_prefix': '#',
    'closing_emoji': '🥰',
    'tone': '轻松热情，口语化，像朋友分享好东西',
    'rules': [
        '标题带日期和软件名',
        '开头用"挑战每周研发一个软件"',
        '功能点前加emoji',
        '结尾加hashtag标签',
        '语气轻松口语化',
        '不要有空行',
    ],
}

# 闲鱼风格模板
XIANYU_STYLE = {
    'title_format': '{name}｜售价 {price} 元',
    'sections': ['标题', '售价', '正文'],
    'tone': '简洁直接，突出性价比和实用性',
    'rules': [
        '标题简洁，软件名+核心卖点',
        '明确标价',
        '正文功能罗列',
        '说明安全性和使用方式',
        '结尾加"小贴士"固定话术',
        '不要有空行',
    ],
    'closing_tip': '小贴士：如服务包含额外费用，请与卖家沟通后再交易',
}

# 朋友圈风格模板
FRIENDSCIRCLE_STYLE = {
    'publisher': '黑夜梦想家',
    'tone': '简短精炼，一句话概括成果，像在朋友圈随手发的',
    'rules': [
        '一句话概括本周成果',
        '简洁不超过3-4行',
        '可以带少量emoji',
        '不要有空行',
    ],
}


def get_style(platform):
    """获取指定平台的风格模板"""
    styles = {
        'xiaohongshu': XIAOHONGSHU_STYLE,
        'xianyu': XIANYU_STYLE,
        'friendscircle': FRIENDSCIRCLE_STYLE,
    }
    return styles.get(platform, {})


def load_samples(platform):
    """加载历史文案样本"""
    file_map = {
        'xiaohongshu': 'xiaohongshu_samples.txt',
        'xianyu': 'xianyu_samples.txt',
        'friendscircle': 'friendscircle_samples.txt',
    }
    fname = file_map.get(platform)
    if not fname:
        return []
    fpath = os.path.join(STYLES_DIR, fname)
    if not os.path.exists(fpath):
        return []
    with open(fpath, 'r', encoding='utf-8') as f:
        return [line.strip() for line in f if line.strip()]


def get_current_week_info():
    """获取当前日期的周信息"""
    from datetime import datetime
    now = datetime.now()
    month = now.month
    # 计算是本月第几周
    first_day = now.replace(day=1)
    week = (now.day + first_day.weekday()) // 7 + 1
    return {'month': month, 'week': week, 'year': now.year}
