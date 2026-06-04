# 文案生成 Skill

自动扫描项目源码和文档，提取信息后一键生成 **小红书 / 闲鱼 / 朋友圈 / Github** 四平台文案 + 宣传封面图。

## 功能

- 扫描源码/文档，自动提取软件名、功能、技术栈、适用场景
- 一键生成四平台文案（风格模板可自定义）
- 自动生成 1200x800 宣传封面图（PNG）
- GitHub README + HTML 项目展示页同步输出
- 一键推送到 GitHub 仓库

## 安装

```bash
pip install -r requirements.txt
```

## 使用

```bash
# 交互模式（可编辑信息、预览文案）
python main.py <项目目录路径>

# 自动模式（跳过确认）
python main.py <项目目录路径> --auto

# 生成后推送到 GitHub
python main.py <项目目录路径> --auto --push
```

## 输出

```
output/
├── 小红书/      # 小红书文案 .txt
├── 闲鱼/        # 闲鱼文案 .txt
├── 朋友圈/      # 朋友圈文案 .txt
├── github/      # README.md + index.html
├── 宣传图/      # PNG 封面图（1-2张）
└── 图片Prompt/  # AI 绘图提示词
```

## 项目结构

```
├── main.py              # CLI 主入口
├── scanner.py           # 项目信息扫描
├── style_analyzer.py    # 风格模板（可自定义）
├── image_maker.py       # HTML 转 PNG 宣传图
├── exporter.py          # 文件导出
├── push_to_github.py    # GitHub 推送
├── generators/          # 四平台文案生成器
├── public_release/      # 去个人化的通用版本
└── output/              # 生成输出
```

## 许可

MIT License
