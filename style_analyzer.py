"""风格分析模块 - 管理文案风格模板，可自定义修改"""

# ============================================================
# 小红书风格模板 — 修改此处即可改变生成风格
# ============================================================
XIAOHONGSHU_STYLE = {
    'title_format': '{name} — 实用工具分享',
    'opening': '又做了一个实用小工具，分享给大家',
    'emoji_prefixes': ['📊', '🧹', '📂', '✅', '💡', '🔍', '🎯', '⚡', '🚀', '💻', '🔧', '📱'],
    'closing': '觉得有用点个赞收藏吧~',
    'hashtag_suffix': '实用软件 工具推荐 效率提升',
}

# ============================================================
# 闲鱼风格模板
# ============================================================
XIANYU_STYLE = {
    'price_section': True,
    'closing_price_hint': '几块钱发网盘链接。',
    'closing_tip': '小贴士：如服务包含额外费用，请与卖家沟通后再交易',
}

# ============================================================
# 朋友圈风格模板
# ============================================================
FRIENDSCIRCLE_STYLE = {
    'date_format': '{year}年{month}月第{week}周成果',
}


def get_style(platform):
    styles = {
        'xiaohongshu': XIAOHONGSHU_STYLE,
        'xianyu': XIANYU_STYLE,
        'friendscircle': FRIENDSCIRCLE_STYLE,
    }
    return styles.get(platform, {})


def get_current_week_info():
    from datetime import datetime
    now = datetime.now()
    month = now.month
    first_day = now.replace(day=1)
    week = (now.day + first_day.weekday()) // 7 + 1
    return {'month': month, 'week': week, 'year': now.year}
