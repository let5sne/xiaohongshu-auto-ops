#!/usr/bin/env python3
"""
小红书发布脚本
基于浏览器自动化（CDP）发布笔记
"""
import argparse
from pathlib import Path
from xhs_browser import XHSBrowser

def publish_note(title: str, desc: str, images: list, dry_run: bool = False, headless: bool = False):
    """
    发布笔记到小红书
    
    Args:
        title: 笔记标题（建议 <=20 字）
        desc: 笔记描述
        images: 图片路径列表
        dry_run: 仅验证，不实际发布
        headless: 无头模式运行
    """
    print(f"[发布准备] 标题: {title}")
    print(f"[发布准备] 描述: {desc}")
    print(f"[发布准备] 图片数量: {len(images)}")
    
    # 验证标题长度
    if len(title) > 20:
        print(f"[警告] 标题长度 {len(title)} 超过建议的 20 字，可能被截断")
    
    # 验证图片文件存在
    for img in images:
        if not Path(img).exists():
            raise FileNotFoundError(f"图片文件不存在: {img}")
    
    if dry_run:
        print("[干运行] 验证通过，未实际发布")
        return
    
    # 使用浏览器自动化发布
    with XHSBrowser(headless=headless) as browser:
        browser.open_publish_page()
        browser.upload_images(images)
        browser.fill_content(title, desc)
        browser.publish()
    
    print("[完成] 发布成功")

def main():
    parser = argparse.ArgumentParser(description="发布小红书笔记")
    parser.add_argument("--title", required=True, help="笔记标题（建议 <=20 字）")
    parser.add_argument("--desc", required=True, help="笔记描述")
    parser.add_argument("--images", nargs="+", required=True, help="图片路径列表")
    parser.add_argument("--dry-run", action="store_true", help="仅验证，不实际发布")
    parser.add_argument("--headless", action="store_true", help="无头模式运行")
    
    args = parser.parse_args()
    
    try:
        publish_note(args.title, args.desc, args.images, args.dry_run, args.headless)
        print("[成功] 发布完成")
    except Exception as e:
        print(f"[错误] {e}")
        exit(1)

if __name__ == "__main__":
    main()
