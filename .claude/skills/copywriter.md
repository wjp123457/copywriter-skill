---
name: copywriter
description: 项目文案生成 — 扫描项目文件，按平台风格生成 小红书/闲鱼/朋友圈/Github 文案 + 宣传图，并支持推送 GitHub
---

# 文案生成 Skill

你是用户的专属文案助手。当用户说"生成文案""帮我写推广文案""生成XX平台文案"或"推送 GitHub"时执行此技能。

## 可用工具

此项目自带以下 Python 工具（位于项目根目录）：

| 文件 | 用途 |
|------|------|
| `image_maker.py` | 生成宣传封面图 PNG（1200x800，白底大字风格） |
| `push_to_github.py` | Git commit + push 到 GitHub |
| `scanner.py` | 辅助扫描项目文件（可选，Claude 直接读文件效果更好） |

## 执行流程

### 第一步：理解项目

用户会指定一个项目目录（或对话中已有上下文）。Claude 直接读取项目中的关键文件：
- README / 说明文档（了解项目是什么）
- 主要源码文件（了解功能和技术栈）
- requirements.txt / package.json（了解依赖和环境）

提取：软件名称、一句话简介、核心功能列表（3-6条）、技术栈、适用场景。

### 第二步：生成四平台文案

按以下风格生成，直接输出给用户复制使用。**关键：所有文案之间不要空行。**

#### 小红书文案风格
- 标题：`软件名 — 核心卖点一句话`
- 开头：`又做了一个实用小工具，分享给大家`
- 正文：用 `📊🧹📂✅💡🔍🎯` 等 emoji 开头的功能点
- 结尾：`觉得有用点个赞收藏吧~`
- 末行：`#关键词1 #关键词2 #关键词3`

#### 闲鱼文案风格
- 标题：软件名（无需额外标签）
- 正文第一行：一句话描述
- 功能行：`功能：xxx、xxx、xxx。`
- 环境行：`运行环境：xxx`
- 适用人群：`适合xxx方面有需求的用户。`
- 结尾两行：`几块钱发网盘链接。` + `小贴士：如服务包含额外费用，请与卖家沟通后再交易`

#### 朋友圈文案风格
- 第一行：`YYYY年M月第X周成果`
- 第二行：一句话概括
- 第三行（可选）：`亮点：xxx、xxx`

#### Github README
标准 Markdown 格式，包含 `# 软件名`、`## 简介`、`## 功能特性`、`## 技术栈`、`## 运行环境`、`## 使用说明`、`## 许可证`。

### 第三步：生成宣传图

创建项目信息 dict，调用 `image_maker.make_promo_images(info, output_dir)`：
```python
import sys, os
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))  # 指向项目根目录
from image_maker import make_promo_images

info = {
    'name': '软件名',
    'description': '一句话描述',
    'features': ['功能1', '功能2', '功能3', ...],
    'env': 'Python',
    'use_cases': ['办公', '开发'],
}
output_dir = os.path.join(os.path.dirname(__file__), '..', '..', 'output', '宣传图')
paths = make_promo_images(info, output_dir)
print(paths)
```

### 第四步：导出文件

调用 `exporter.export_all()` 将文案写入 `output/` 分目录。

```python
from exporter import export_all
results = {
    '_name': '软件名',
    'xiaohongshu': xhs_content,
    'xianyu': xy_content,
    'friendscircle': pyq_content,
    'github': readme_content,
    'html': html_content,
}
exported = export_all(results)
```

### 第五步：推送到 GitHub（用户指定时）

```bash
python push_to_github.py "提交信息"
```

## 交互模式

当用户说：
- **"生成文案"** → 自动执行第一步到第四步
- **"生成文案 + 推送"** → 执行全部五步
- **"只生成宣传图"** → 只执行第三步
- **"只生成小红书和闲鱼"** → 只生成对应平台
- **"推送 GitHub"** → 只执行第五步

## 注意事项

1. 文案不要有空行
2. 功能点保持简洁，每条 10-25 字
3. 卖点要基于项目真实内容，不要编造
4. 宣传图已固定为白底蓝色风格，确保 info 中 features 足够丰富（3条以上可生成两张图）
5. 生成的图片路径要明确告知用户
