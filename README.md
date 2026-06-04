<picture>
  <source media="(prefers-color-scheme: dark)" srcset="https://via.placeholder.com/1200x300/0d1117/58a6ff?text=Copywriter+Skill">
  <img src="https://via.placeholder.com/1200x300/f6f8fa/1a73e8?text=Copywriter+Skill" alt="banner" width="100%">
</picture>

# 文案生成 Skill

> 写完软件，说句话就能生成小红书、闲鱼、朋友圈、Github 文案和宣传图。

## 两种用法

### 方式一：Claude Code Skill（推荐）

在 Claude Code 对话中直接说：

```
帮我生成文案 <你的项目目录>
生成文案 + 推送 GitHub
只生成宣传图
```

Skill 会读取你的项目文件，理解功能后按风格模板生成。

**安装**：复制 `.claude/skills/copywriter.md` 到你的项目的 `.claude/skills/` 目录。

### 方式二：Python CLI

```bash
pip install -r requirements.txt
python main.py <项目目录> --auto
```

## 生成内容

| 平台 | 输出 | 格式 |
|------|------|------|
| 小红书 | 带 emoji 功能点 + hashtag | `.txt` |
| 闲鱼 | 标题 + 功能 + 定价 | `.txt` |
| 朋友圈 | 简洁一句话版本 | `.txt` |
| Github | 标准 README + HTML 展示页 | `.md` + `.html` |
| 宣传图 | 1200x800 封面卡片 | `.png` |

## 效果预览

生成结果示例：

```
output/
├── 宣传图/
│   ├── xxx_宣传图.png    ← 小红书/闲鱼封面图
│   └── xxx_宣传图2.png   ← 功能详情图（可选）
├── 小红书/xxx.txt        ← 直接复制发布
├── 闲鱼/xxx.txt
├── 朋友圈/xxx.txt
├── github/
│   ├── xxx.md            ← GitHub 仓库首页
│   └── index.html        ← 浏览器展示页
└── 图片Prompt/xxx.txt    ← AI 绘图提示词
```

## 自定义风格

编辑 `style_analyzer.py`，修改开头、结尾、emoji 风格：

```python
XIAOHONGSHU_STYLE = {
    'title_format': '{name} — 实用工具分享',
    'opening': '又做了一个实用小工具，分享给大家',
    'emoji_prefixes': ['📊', '🧹', '📂', ...],
    'closing': '觉得有用点个赞收藏吧~',
    'hashtag_suffix': '实用软件 工具推荐 效率提升',
}
```

## 项目结构

```
├── main.py              # CLI 主入口
├── scanner.py           # 项目信息扫描
├── style_analyzer.py    # 风格模板（改这里自定义风格）
├── image_maker.py       # 宣传图生成（HTML → PNG）
├── generators/          # 四平台文案生成器
├── exporter.py          # 文件导出
├── push_to_github.py    # 一键推送 GitHub
└── .claude/skills/      # Claude Code Skill 定义
    └── copywriter.md    # ← 这个文件就是 Skill 本体
```

## 依赖

- Python 3.8+
- `python-docx` — 读取说明文档
- `html2image` — 宣传图生成（需要 Edge/Chrome 浏览器）
- 无需 API Key，纯本地运行

## 许可

MIT
