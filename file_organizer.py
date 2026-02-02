#!/usr/bin/env python3
"""
何以真的文件分类整理工具
自动整理Downloads文件夹，按类型分类（图片、文档、代码、视频、音频等）
"""

import os
import shutil
from pathlib import Path
from datetime import datetime

# 文件类型映射
FILE_CATEGORIES = {
    # 图片
    'Images': ['.jpg', '.jpeg', '.png', '.gif', '.webp', '.bmp', '.svg', '.ico', '.heic'],
    # 文档
    'Documents': ['.pdf', '.doc', '.docx', '.txt', '.rtf', '.md', '.pages'],
    # 表格/演示文稿
    'Spreadsheets': ['.xls', '.xlsx', '.csv', '.numbers'],
    'Presentations': ['.ppt', '.pptx', '.key'],
    # 代码
    'Code': ['.py', '.js', '.ts', '.html', '.css', '.java', '.c', '.cpp', '.h', '.swift', '.go', '.rs', '.php', '.rb', '.sh', '.json', '.xml', '.yaml', '.yml'],
    # 压缩包
    'Archives': ['.zip', '.rar', '.7z', '.tar', '.gz', '.bz2'],
    # 视频
    'Videos': ['.mp4', '.mov', '.avi', '.mkv', '.flv', '.wmv', '.webm'],
    # 音频
    'Audio': ['.mp3', '.wav', '.aac', '.flac', '.m4a', '.ogg', '.wma'],
    # 应用程序
    'Applications': ['.app', '.dmg', '.pkg', '.exe', '.msi', '.deb', '.rpm'],
    # 其他
    'Other': []
}


class FileOrganizer:
    def __init__(self, source_dir=None, dry_run=False):
        """
        初始化文件整理器

        Args:
            source_dir: 要整理的目录路径，默认是Downloads文件夹
            dry_run: 是否只预览，不实际移动文件
        """
        self.source_dir = Path(source_dir) if source_dir else Path.home() / "Downloads"
        self.dry_run = dry_run
        self.move_log = []

    def get_category(self, file_path):
        """根据文件扩展名确定分类"""
        ext = file_path.suffix.lower()

        for category, extensions in FILE_CATEGORIES.items():
            if ext in extensions:
                return category

        return 'Other'

    def scan_files(self):
        """扫描源目录，返回所有文件的分类信息"""
        files_info = {}

        for item in self.source_dir.iterdir():
            if item.is_file():
                # 跳过已经在分类文件夹里的文件
                parent_name = item.parent.name
                if parent_name in FILE_CATEGORIES.keys():
                    continue

                category = self.get_category(item)
                if category not in files_info:
                    files_info[category] = []
                files_info[category].append(item)

        return files_info

    def create_category_dirs(self, files_info):
        """创建分类文件夹"""
        for category in files_info.keys():
            category_dir = self.source_dir / category
            if not category_dir.exists() and not self.dry_run:
                category_dir.mkdir(exist_ok=True)
                print(f"📁 创建文件夹: {category}")
            elif not self.dry_run:
                print(f"📁 文件夹已存在: {category}")

    def move_files(self, files_info):
        """移动文件到对应分类文件夹"""
        for category, files in files_info.items():
            print(f"\n📂 {category}:")
            category_dir = self.source_dir / category

            for file_path in files:
                target_path = category_dir / file_path.name

                # 如果目标位置已有同名文件，添加时间戳
                if target_path.exists():
                    timestamp = datetime.now().strftime("%Y%m%d_%H%M%S")
                    stem = file_path.stem
                    suffix = file_path.suffix
                    target_path = category_dir / f"{stem}_{timestamp}{suffix}"

                if self.dry_run:
                    print(f"  [预览] {file_path.name} -> {category}/")
                else:
                    try:
                        shutil.move(str(file_path), str(target_path))
                        print(f"  ✅ {file_path.name}")
                        self.move_log.append({
                            'file': file_path.name,
                            'from': str(file_path.parent),
                            'to': str(target_path.parent),
                            'time': datetime.now().strftime("%Y-%m-%d %H:%M:%S")
                        })
                    except Exception as e:
                        print(f"  ❌ {file_path.name} - 失败: {e}")

    def save_log(self):
        """保存移动日志"""
        if not self.move_log:
            return

        log_file = self.source_dir / f"organize_log_{datetime.now().strftime('%Y%m%d_%H%M%S')}.txt"

        with open(log_file, 'w', encoding='utf-8') as f:
            f.write("=" * 60 + "\n")
            f.write("文件整理日志\n")
            f.write(f"时间: {datetime.now().strftime('%Y-%m-%d %H:%M:%S')}\n")
            f.write(f"整理目录: {self.source_dir}\n")
            f.write("=" * 60 + "\n\n")

            for entry in self.move_log:
                f.write(f"文件: {entry['file']}\n")
                f.write(f"从: {entry['from']}\n")
                f.write(f"到: {entry['to']}\n")
                f.write(f"时间: {entry['time']}\n")
                f.write("-" * 40 + "\n")

        print(f"\n📄 日志已保存: {log_file}")

    def organize(self):
        """执行文件整理"""
        print("=" * 60)
        print("📂 何以真的文件整理工具")
        print("=" * 60)
        print(f"整理目录: {self.source_dir}")
        print(f"模式: {'预览模式（不会移动文件）' if self.dry_run else '实际整理模式'}")
        print("=" * 60)

        # 扫描文件
        print("\n🔍 扫描文件中...")
        files_info = self.scan_files()

        if not files_info:
            print("✅ 没有需要整理的文件")
            return

        # 显示统计
        total_files = sum(len(files) for files in files_info.values())
        print(f"\n📊 找到 {total_files} 个文件，分布在 {len(files_info)} 个分类中：")

        for category, files in sorted(files_info.items()):
            print(f"  {category}: {len(files)} 个文件")

        # 预览分类
        if self.dry_run:
            print("\n📋 预览将要整理的文件：")
            for category, files in sorted(files_info.items()):
                if files:
                    print(f"\n  [{category}]")
                    for file_path in sorted(files):
                        print(f"    - {file_path.name}")

        # 确认
        if not self.dry_run:
            print("\n⚠️  即将开始整理文件，请确认...")
            confirm = input("继续？(yes/no): ").lower().strip()

            if confirm != 'yes':
                print("❌ 已取消")
                return

        # 创建分类文件夹
        print("\n📁 创建分类文件夹...")
        self.create_category_dirs(files_info)

        # 移动文件
        print("\n📦 开始整理文件...")
        self.move_files(files_info)

        # 保存日志
        if not self.dry_run and self.move_log:
            self.save_log()

        print("\n✅ 整理完成！")
        print("=" * 60)


if __name__ == "__main__":
    import sys

    # 支持命令行参数
    dry_run = '--dry-run' in sys.argv or '-n' in sys.argv
    source_dir = None

    for arg in sys.argv[1:]:
        if not arg.startswith('-'):
            source_dir = arg
            break

    # 运行整理器
    organizer = FileOrganizer(source_dir=source_dir, dry_run=dry_run)
    organizer.organize()
