# 文案生成工具

自动扫描项目源码和文档，提取项目信息，一键生成多平台推广文案和宣传图片。

## 功能

- 扫描源码/文档，自动提取软件名、功能、技术栈、适用场景
- 一键生成 小红书 / 闲鱼 / 朋友圈 / Github 四平台文案
- 自动生成 1200x800 宣传封面图（PNG）
- GitHub README + 项目展示页（HTML）同步输出
- 文案风格可自定义（模板化设计）

## 安装

```bash
pip install -r requirements.txt
```

## 使用

```bash
# 交互模式
python main.py <项目目录路径>

# 自动模式（跳过确认）
python main.py <项目目录路径> --auto

# 生成后推送到 GitHub
python main.py <项目目录路径> --auto --push
```

## 输出

生成的文件按平台分类存放在 `output/` 目录下：

| 目录 | 内容 |
|------|------|
| output/小红书/ | 小红书文案 |
| output/闲鱼/ | 闲鱼文案 |
| output/朋友圈/ | 朋友圈文案 |
| output/github/ | README.md + 项目展示页 |
| output/宣传图/ | PNG 宣传封面图 |

## 自定义风格

编辑 `style_analyzer.py` 中的模板和 `generators/` 目录下的生成器，即可适配你自己的写作风格。
