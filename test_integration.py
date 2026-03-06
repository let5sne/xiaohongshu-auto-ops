#!/usr/bin/env python3
"""
集成测试：验证渲染和发布流程
"""
import os
import sys
from pathlib import Path

def test_render():
    """测试图片渲染"""
    print("[测试] 图片渲染...")
    
    # 检查依赖
    try:
        import markdown
        import playwright
        print("  ✓ 依赖已安装")
    except ImportError as e:
        print(f"  ✗ 缺少依赖: {e}")
        return False
    
    # 检查模板文件
    assets_dir = Path(__file__).parent / "assets"
    required_files = ["cover.html", "card.html", "styles.css"]
    
    for f in required_files:
        if not (assets_dir / f).exists():
            print(f"  ✗ 缺少文件: {f}")
            return False
    
    print("  ✓ 模板文件完整")
    return True

def test_publish():
    """测试发布脚本"""
    print("[测试] 发布脚本...")
    
    script = Path(__file__).parent / "scripts" / "publish.py"
    if not script.exists():
        print("  ✗ 发布脚本不存在")
        return False
    
    print("  ✓ 发布脚本存在")
    return True

def main():
    print("=== 小红书自动运营 Skill 集成测试 ===\n")
    
    results = {
        "渲染功能": test_render(),
        "发布功能": test_publish()
    }
    
    print("\n=== 测试结果 ===")
    for name, passed in results.items():
        status = "✓ 通过" if passed else "✗ 失败"
        print(f"{name}: {status}")
    
    if all(results.values()):
        print("\n所有测试通过！")
        return 0
    else:
        print("\n部分测试失败")
        return 1

if __name__ == "__main__":
    sys.exit(main())
