"""文件导出模块 - 将生成的文案按平台分目录导出"""
import os


# 平台配置：(目录名, 文件扩展名)
PLATFORM_CONFIG = {
    'xiaohongshu': ('小红书', '.txt'),
    'xianyu': ('闲鱼', '.txt'),
    'friendscircle': ('朋友圈', '.txt'),
    'github': ('github', '.md'),
    'html': ('github', '.html'),
    'image_prompts': ('图片Prompt', '.txt'),
}

BASE_OUTPUT_DIR = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'output')


def export_all(results, output_dir=None):
    """导出所有平台文案到对应目录
    Args:
        results: dict, key=平台名, value=文案内容
        output_dir: 输出根目录，默认为项目下 output/
    Returns:
        dict, key=平台名, value=导出文件路径
    """
    if output_dir is None:
        output_dir = BASE_OUTPUT_DIR

    exported = {}
    for platform, content in results.items():
        if platform not in PLATFORM_CONFIG:
            continue
        subdir, ext = PLATFORM_CONFIG[platform]
        dir_path = os.path.join(output_dir, subdir)
        os.makedirs(dir_path, exist_ok=True)

        # HTML 固定用 index.html
        if platform == 'html':
            fpath = os.path.join(dir_path, 'index.html')
        else:
            # 文件名用软件名
            name = results.get('_name', 'output')
            safe_name = _safe_filename(name)
            fpath = os.path.join(dir_path, f'{safe_name}{ext}')

        with open(fpath, 'w', encoding='utf-8') as f:
            f.write(content)

        exported[platform] = fpath

    return exported


def _safe_filename(name):
    """清理文件名，去除非法字符"""
    illegal = '<>:"/\\|?*'
    for ch in illegal:
        name = name.replace(ch, '_')
    return name.strip() or 'output'
