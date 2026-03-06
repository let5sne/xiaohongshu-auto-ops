#!/bin/bash
# 小红书发布完整流程示例

set -e

SKILL_DIR="$HOME/.openclaw/skills/xiaohongshu-auto-ops"
OUTPUT_DIR="/tmp/xhs_output"

echo "=== 小红书发布流程测试 ==="

# 1. 激活虚拟环境
cd "$SKILL_DIR"
source venv/bin/activate

# 2. 渲染图片
echo "[步骤1] 渲染图片..."
python3 scripts/render_xhs.py examples/demo.md \
  -t retro \
  -m auto-split \
  -o "$OUTPUT_DIR"

# 3. 检查生成的图片
echo "[步骤2] 检查生成的图片..."
ls -lh "$OUTPUT_DIR"/*.png

# 4. 发布（干运行）
echo "[步骤3] 发布测试（干运行）..."
python3 scripts/publish.py \
  --title "春日穿搭分享" \
  --desc "温柔系穿搭推荐 #春日穿搭 #温柔风" \
  --images "$OUTPUT_DIR"/*.png \
  --dry-run

echo "=== 测试完成 ==="
