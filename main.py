"""
文案生成工具 - 主入口
自动读取项目源码/文档，一键生成多平台推广文案

用法：python main.py <项目目录路径> [--auto] [--push]
"""
import sys
import os
import io

if sys.platform == 'win32':
    sys.stdout = io.TextIOWrapper(sys.stdout.buffer, encoding='utf-8', errors='replace')
    sys.stdin = io.TextIOWrapper(sys.stdin.buffer, encoding='utf-8', errors='replace')

sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))

from scanner import scan_project
from generators import (generate_xiaohongshu, generate_xianyu,
                        generate_friendscircle, generate_github,
                        generate_html, generate_image_prompts)
from exporter import export_all
from image_maker import make_promo_images


def main():
    if len(sys.argv) < 2:
        print('用法：python main.py <项目目录路径> [--auto] [--push]')
        print('  --auto  跳过确认，直接生成')
        print('  --push  生成后推送到 GitHub')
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

    # 4. 生成
    print('\n正在生成...')
    results = {'_name': info['name']}
    results['xiaohongshu'] = generate_xiaohongshu(info)
    results['xianyu'] = generate_xianyu(info)
    results['friendscircle'] = generate_friendscircle(info)
    results['github'] = generate_github(info)
    results['html'] = generate_html(info)
    prompt1, prompt2 = generate_image_prompts(info)
    results['image_prompts'] = prompt1 + '\n\n' + prompt2

    # 5. 导出
    exported = export_all(results)
    print('\n生成完毕！')
    for platform, fpath in exported.items():
        names = {'xiaohongshu': '小红书文案', 'xianyu': '闲鱼文案',
                 'friendscircle': '朋友圈文案', 'github': 'README',
                 'html': 'HTML展示页', 'image_prompts': '绘图Prompt'}
        print(f'  {names.get(platform, platform)}: {fpath}')

    # 6. 宣传图
    img_dir = os.path.join(os.path.dirname(os.path.abspath(__file__)), 'output', '宣传图')
    try:
        imgs = make_promo_images(info, img_dir)
        for i, p in enumerate(imgs, 1):
            print(f'  宣传图{i}: {p}')
    except Exception as e:
        print(f'  宣传图生成失败: {e}')

    # 7. 推送到 GitHub
    if '--push' in sys.argv:
        import push_to_github
        print('\n正在推送到 GitHub...')
        push_to_github.push(os.path.dirname(os.path.abspath(__file__)))

    print('\n完成！')


def _edit_info(info):
    print('\n编辑项目信息（直接回车保持原值）：')
    val = input(f'  软件名称 [{info["name"]}]: ').strip()
    if val:
        info['name'] = val
    val = input(f'  项目描述 [{info["description"][:30]}...]: ').strip()
    if val:
        info['description'] = val
    print(f'  当前功能列表 ({len(info["features"])} 项):')
    for i, f in enumerate(info["features"], 1):
        print(f'    {i}. {f}')
    val = input('  添加新功能（回车跳过）: ').strip()
    if val:
        info['features'].append(val)
    val = input(f'  运行环境 [{info["env"]}]: ').strip()
    if val:
        info['env'] = val
    return info


if __name__ == '__main__':
    main()
