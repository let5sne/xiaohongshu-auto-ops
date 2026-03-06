# 小红书全自动运营 Skill

## 功能概述

集成图片渲染 + 自动发布 + 评论回复 + 爆款复刻的完整运营方案。

- 自动生成小红书笔记内容（文本）
- 自动渲染精美图片卡片（8套主题可选）
- 自动发布到小红书
- 自动回复评论
- 爆款笔记复刻

## 使用前准备

1. 先读取 `persona.md`（账号人设/语气/回复风格）
2. 所有对外文案必须遵循 persona 定义的风格

## 核心工具

### 1. render_xhs_card
生成小红书风格的图片卡片

**调用方式**:
```bash
python scripts/render_xhs.py <content.md> -t <theme> -m <mode> -o <output_dir>
```

**参数**:
- `content.md`: Markdown 内容文件路径
- `-t, --theme`: 主题名称（default/playful-geometric/neo-brutalism/botanical/professional/retro/terminal/sketch）
- `-m, --mode`: 分页模式（separator/auto-fit/auto-split/dynamic）
- `-o, --output`: 输出目录

**返回**: 生成的图片路径（cover.png + card_1.png, card_2.png...）

### 2. publish_xhs
发布笔记到小红书（待实现）

**调用方式**:
```bash
python scripts/publish.py --title "标题" --desc "描述" --images cover.png card_1.png
```

## 使用流程

### 发布笔记
1. 用户：`帮我发一篇关于XX的小红书笔记，使用retro主题`
2. 生成 Markdown 内容（遵循 persona.md 风格）
3. 保存为临时文件（如 `/tmp/xhs_content.md`）
4. 调用 render_xhs.py 生成图片
5. 调用 publish.py 发布（待实现）

### 回复评论（待实现）
1. 用户：`帮我检查小红书最新评论并回复`
2. 获取未回复评论列表
3. 根据 persona.md 生成回复
4. 自动发送回复

### 爆款复刻（待实现）
1. 用户：`帮我复刻爆款笔记 <URL>`
2. 分析爆款笔记的核心要素
3. 生成类似风格的内容
4. 渲染图片并发布

## 注意事项

- 首次使用需要扫码登录小红书
- 图片默认尺寸 1080×1440px（3:4 比例）
- 建议使用 auto-split 模式自动分页
- 所有文案必须符合 persona.md 定义的风格
