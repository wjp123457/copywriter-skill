"""
文案生成 Skill - 主入口
自动读取项目源码/文档，一键生成小红书、闲鱼、朋友圈、Github 四平台文案

用法：python main.py <项目目录路径> [--auto]
"""
import sys
import os
import io

# Windows 控制台 UTF-8 输出
if sys.platform == 'win32':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
    sys.stdin = io.TextIOWrapper(sys.stdin.buffer, encoding='utf-8', errors='replace')

# 确保当前目录在 path 中
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from scanner import scan_project
from generators import generate_xiaohongshu, generate_xianyu, generate_friendscircle, generate_github, generate_html, generate_image_prompts
from exporter import export_all
from image_maker import make_promo_images


def main():
    if len(sys.argv) < 2:
        print('用法：python main.py <项目目录路径> [--auto]')
        print('  --auto    跳过确认，直接生成')
        sys.exit(1)

    project_dir = sys.argv[1]
    auto_mode = '--auto' in sys.argv

    if not os.path.isdir(project_dir):
        print(f'错误：目录不存在 - {project_dir}')
        sys.exit(1)

    # 1. 扫描项目
    print(f'正在扫描项目: {project_dir}')
    print('-' * 40)
    info = scan_project(project_dir)

    # 2. 展示提取结果
    print(f'软件名称: {info["name"]}')
    print(f'项目描述: {info["description"] or "(未提取到)"}')
    print(f'功能列表: {len(info["features"])} 项')
    for i, f in enumerate(info["features"], 1):
        print(f'  {i}. {f}')
    print(f'技术栈: {", ".join(info["tech_stack"]) or "(未提取到)"}')
    print(f'运行环境: {info["env"] or "(未提取到)"}')
    print(f'适用场景: {", ".join(info["use_cases"]) or "(未提取到)"}')
    print(f'扫描文件数: {len(info["files_scanned"])}')
    print('-' * 40)

    # 3. 确认/编辑
    if not auto_mode:
        print('是否需要修改以上信息？')
        print('  直接回车 = 确认生成')
        print('  输入 e = 编辑信息')
        choice = input('> ').strip().lower()
        if choice == 'e':
            info = _edit_info(info)

    # 4. 生成四平台文案
    print('\n正在生成文案...')
    results = {'_name': info['name']}
    results['xiaohongshu'] = generate_xiaohongshu(info)
    results['xianyu'] = generate_xianyu(info)
    results['friendscircle'] = generate_friendscircle(info)
    results['github'] = generate_github(info)
    results['html'] = generate_html(info)
    # 生成图片 Prompt
    prompt1, prompt2 = generate_image_prompts(info)
    results['image_prompts'] = prompt1 + '\n\n' + prompt2

    # 5. 导出文件
    exported = export_all(results)
    print('\n文案生成完毕！导出文件：')
    for platform, fpath in exported.items():
        platform_names = {
            'xiaohongshu': '小红书',
            'xianyu': '闲鱼',
            'friendscircle': '朋友圈',
            'github': 'Github',
            'html': 'HTML展示页',
            'image_prompts': '图片Prompt',
        }
        print(f'  {platform_names.get(platform, platform)}: {fpath}')

    # 5.5 生成宣传图
    img_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'output', '宣传图')
    try:
        imgs = make_promo_images(info, img_dir)
        for i, img_path in enumerate(imgs, 1):
            print(f'  宣传图{i}: {img_path}')
    except Exception as e:
        print(f'  宣传图生成失败（需安装 html2image: pip install html2image）: {e}')

    # 6. 预览
    if not auto_mode:
        print('\n是否预览文案？(输入平台名或回车跳过)')
        print('  可选: xiaohongshu / xianyu / friendscircle / github / all')
        preview = input('> ').strip().lower()
        if preview == 'all':
            for p in ['xiaohongshu', 'xianyu', 'friendscircle', 'github']:
                _preview(p, results[p])
        elif preview in results:
            _preview(preview, results[preview])

    # 7. 推送到 GitHub
    if '--push' in sys.argv:
        import push_to_github
        print('\n正在推送到 GitHub...')
        push_to_github.push(os.path.dirname(os.path.abspath(__file__)))

    print('\n完成！')


def _edit_info(info):
    """交互式编辑项目信息"""
    print('\n编辑项目信息（直接回车保持原值）：')

    val = input(f'  软件名称 [{info["name"]}]: ').strip()
    if val:
        info['name'] = val

    val = input(f'  项目描述 [{info["description"][:30]}...]: ').strip()
    if val:
        info['description'] = val

    print(f'  当前功能列表 ({len(info["features"])} 项):')
    for i, f in enumerate(info['features'], 1):
        print(f'    {i}. {f}')
    val = input('  添加新功能（回车跳过）: ').strip()
    if val:
        info['features'].append(val)

    val = input(f'  运行环境 [{info["env"]}]: ').strip()
    if val:
        info['env'] = val

    return info


def _preview(platform, content):
    """预览文案"""
    names = {
        'xiaohongshu': '小红书',
        'xianyu': '闲鱼',
        'friendscircle': '朋友圈',
        'github': 'Github',
    }
    print(f'\n{"=" * 40}')
    print(f'  {names.get(platform, platform)} 文案预览')
    print(f'{"=" * 40}')
    print(content)
    print(f'{"=" * 40}\n')


if __name__ == '__main__':
    main()
