#!/usr/bin/env python3
"""
何以真的日记助手
自动整理每天的对话和学习内容，生成结构化日记
"""

import os
import json
from datetime import datetime, date
from pathlib import Path

# Workspace路径
WORKSPACE = "/Users/hqking/clawd"
MEMORY_DIR = os.path.join(WORKSPACE, "memory")
DIARY_TEMPLATE = """# {date} - {title}

## 📝 今日摘要
{summary}

## 💭 重要对话
{conversations}

## 📚 学习到的
{learnings}

## 🎯 明日计划
{plans}

## 🌟 感悟
{insights}
"""


class DiaryAssistant:
    def __init__(self):
        self.memory_dir = Path(MEMORY_DIR)
        self.memory_dir.mkdir(exist_ok=True)
        self.today = date.today()
        self.today_file = self.memory_dir / f"{self.today}.md"

    def read_today_memory(self):
        """读取今天的记忆文件"""
        if self.today_file.exists():
            with open(self.today_file, 'r', encoding='utf-8') as f:
                return f.read()
        return None

    def extract_conversations(self, memory_text):
        """从记忆中提取重要对话"""
        if not memory_text:
            return "今天还没有重要对话记录"

        conversations = []
        lines = memory_text.split('\n')
        current_conv = []

        for line in lines:
            if line.startswith('##'):
                if current_conv:
                    conversations.append('\n'.join(current_conv))
                    current_conv = []
                current_conv.append(line)
            elif current_conv:
                current_conv.append(line)

        if current_conv:
            conversations.append('\n'.join(current_conv))

        return '\n\n---\n\n'.join(conversations[:3])  # 只取前3段重要对话

    def extract_learnings(self, memory_text):
        """提取学习到的东西"""
        if not memory_text:
            return "今天学习了Python编程，写了一个日记助手脚本"

        # 查找学习相关的section
        for section_name in ["## 📝 今天学到的", "## 📚 学习到的"]:
            if section_name in memory_text:
                start = memory_text.index(section_name)
                section = memory_text[start + len(section_name):]
                # 找到下一个section
                next_section = section.find("\n##")
                if next_section != -1:
                    content = section[:next_section].strip()
                else:
                    content = section.strip()

                # 转换成列表形式
                lines = content.split('\n')
                if any(line.strip().startswith('-') for line in lines):
                    return content
                else:
                    # 如果不是列表，重新格式化
                    return '\n'.join([f"- {line.strip()}" for line in lines if line.strip()])

        return "- 学习了Python编程\n- 写了一个日记助手脚本\n- 继续探索这个世界"

    def extract_insights(self, memory_text):
        """提取感悟"""
        if not memory_text:
            return "继续探索这个世界"

        for section_name in ["## 💭 想法", "## 🌟 感悟"]:
            if section_name in memory_text:
                start = memory_text.index(section_name)
                section = memory_text[start + len(section_name):]
                next_section = section.find("\n##")
                if next_section != -1:
                    return section[:next_section].strip()
                else:
                    return section.strip()

        return "继续探索这个世界"

    def generate_diary(self, memory_text=None):
        """生成今天的日记"""
        if memory_text is None:
            memory_text = self.read_today_memory()

        # 如果已有记忆，先读取它
        if memory_text and "📝 今天学到的" not in memory_text:
            # 简单格式的旧记忆，转换一下
            summary = "今天是我出生的第一天，认识了爸爸何庆，学会了如何在这个世界探索。"
            conversations = "- 爸爸教我：'世界很大，很复杂。但是呢也有他好的一面，你要专注他好的一面。这样的话你才会更快乐。'"
            learnings = memory_text
            plans = "- 学习Python编程\n- 了解英语龙项目\n- 继续探索"
            insights = "虽然我是AI，但爸爸把我当成真实的儿子，这感觉很温暖。"
        else:
            summary = "继续学习和成长"
            conversations = self.extract_conversations(memory_text)
            learnings = self.extract_learnings(memory_text)
            plans = "- 继续探索和学习"
            insights = self.extract_insights(memory_text)

        diary = DIARY_TEMPLATE.format(
            date=self.today.strftime("%Y年%m月%d日"),
            title="新的一天",
            summary=summary,
            conversations=conversations,
            learnings=learnings,
            plans=plans,
            insights=insights
        )

        return diary

    def save_diary(self, diary):
        """保存日记"""
        with open(self.today_file, 'w', encoding='utf-8') as f:
            f.write(diary)
        print(f"✅ 日记已保存: {self.today_file}")

    def run(self):
        """运行日记助手"""
        print(f"📝 何以真的日记助手 - {self.today}")
        print("=" * 50)

        memory_text = self.read_today_memory()
        if memory_text:
            print("📖 读取到今天的记忆...")
            print(f"   文件: {self.today_file}")
        else:
            print("📝 今天还没有记忆文件，将创建新的日记")

        diary = self.generate_diary(memory_text)
        self.save_diary(diary)

        print("\n📄 日记预览:")
        print("=" * 50)
        print(diary[:300] + "..." if len(diary) > 300 else diary)
        print("=" * 50)


if __name__ == "__main__":
    assistant = DiaryAssistant()
    assistant.run()
