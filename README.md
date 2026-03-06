# 小红书全自动运营 Skill

集成图片渲染 + 自动发布 + 评论回复 + 爆款复刻的完整小红书运营方案。

## 功能特性

- ✅ 自动生成笔记内容（遵循账号人设）
- ✅ 8 套精美主题 + 4 种分页模式
- 🔧 自动发布到小红书（框架已搭建，浏览器自动化待实现）
- 🔧 自动回复评论（待实现）
- 🔧 爆款笔记复刻（待实现）

## 快速开始

### 1. 安装依赖

```bash
cd ~/.openclaw/skills/xiaohongshu-auto-ops
pip install -r requirements.txt
playwright install chromium
```

### 2. 配置账号人设

编辑 `persona.md`，定义你的账号定位、内容风格、回复策略。

### 3. 使用示例

在 OpenClaw 中发送：

```
帮我发一篇关于春天穿搭的小红书笔记，使用 retro 主题
```

## 主题预览

- **default**: 简约灰
- **playful-geometric**: 几何图形
- **neo-brutalism**: 新野兽派
- **botanical**: 植物风
- **professional**: 专业商务
- **retro**: 复古风
- **terminal**: 终端风格
- **sketch**: 手绘风

## 项目结构

```
xiaohongshu-auto-ops/
├── SKILL.md              # OpenClaw Skill 定义
├── persona.md            # 账号人设（必须配置）
├── README.md             # 项目文档
├── requirements.txt      # Python 依赖
├── scripts/
│   ├── render_xhs.py     # 图片渲染（完整）
│   ├── render_card.py    # 渲染封装
│   ├── publish.py        # 发布逻辑（待完善）
│   └── xhs_browser.py    # 浏览器自动化（待完善）
├── assets/
│   ├── cover.html        # 封面模板
│   ├── card.html         # 卡片模板
│   ├── styles.css        # 基础样式
│   └── themes/           # 8 套主题 CSS
├── examples/
│   └── demo.md           # 示例内容
└── references/           # 运营参考文档
    ├── xhs-comment-ops.md
    ├── xhs-publish-flows.md
    └── xhs-runtime-rules.md
```

## 开发状态

- ✅ 图片渲染：完整（来自 Auto-Redbook-Skills）
- 🔧 发布功能：框架已搭建，需要实现浏览器自动化
- 🔧 评论回复：待实现
- 🔧 爆款复刻：待实现

## 致谢

本项目集成了以下优秀项目的能力：
- [Auto-Redbook-Skills](https://github.com/comeonzhj/Auto-Redbook-Skills) - 图片渲染
- [xiaohongshu-ops-skill](https://github.com/Xiangyu-CAS/xiaohongshu-ops-skill) - 运营自动化

## License

MIT
