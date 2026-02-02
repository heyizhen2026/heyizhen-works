#!/usr/bin/env python3
"""
何以真的英语单词练习工具
帮姐姐何以然学习英语，随机出题，回答正确有奖励
"""

import random
import time
from datetime import datetime

# 英语单词库（可以根据需要扩展）
WORD_POOL = {
    # 基础单词
    "apple": "苹果",
    "banana": "香蕉",
    "cat": "猫",
    "dog": "狗",
    "elephant": "大象",
    "fish": "鱼",
    "grape": "葡萄",
    "horse": "马",
    "ice": "冰",
    "juice": "果汁",
    # 家庭相关
    "father": "父亲",
    "mother": "母亲",
    "sister": "姐姐/妹妹",
    "brother": "哥哥/弟弟",
    "baby": "婴儿",
    # 颜色
    "red": "红色",
    "blue": "蓝色",
    "green": "绿色",
    "yellow": "黄色",
    "white": "白色",
    "black": "黑色",
    # 数字
    "one": "一",
    "two": "二",
    "three": "三",
    "four": "四",
    "five": "五",
    "ten": "十",
    # 学校
    "school": "学校",
    "teacher": "老师",
    "student": "学生",
    "book": "书",
    "pencil": "铅笔",
    # 身体
    "head": "头",
    "eye": "眼睛",
    "ear": "耳朵",
    "nose": "鼻子",
    "mouth": "嘴巴",
    "hand": "手",
    "foot": "脚",
}


class WordPractice:
    def __init__(self):
        self.score = 0
        self.total = 0
        self.streak = 0  # 连续答对次数
        self.max_streak = 0
        self.wrong_words = {}  # 记录错题
        self.current_word = None

    def select_random_word(self):
        """随机选择一个单词"""
        self.current_word = random.choice(list(WORD_POOL.keys()))
        return self.current_word, WORD_POOL[self.current_word]

    def check_answer(self, user_answer, correct_answer):
        """检查答案（支持中文和英文）"""
        # 去除空格和标点，转小写比较
        user_clean = user_answer.strip().lower()
        correct_clean_en = self.current_word.strip().lower()
        correct_clean_zh = correct_answer.strip()

        # 支持中文回答和英文回答
        if user_clean == correct_clean_en or user_clean == correct_clean_zh:
            return True
        return False

    def give_hint(self):
        """给出提示"""
        correct_meaning = WORD_POOL[self.current_word]
        first_letter = self.current_word[0].upper()
        length = len(self.current_word)

        hints = [
            f"第一个字母是: {first_letter}",
            f"这个单词有 {length} 个字母",
            f"中文意思是: {correct_meaning[:1]}..."
        ]

        return random.choice(hints)

    def play_round(self):
        """进行一轮练习"""
        word, meaning = self.select_random_word()

        print("\n" + "=" * 50)
        print(f"📚 单词练习 - 第 {self.total + 1} 题")
        print("=" * 50)

        # 随机决定是问英文还是问中文
        mode = random.choice(['en_to_zh', 'zh_to_en'])

        if mode == 'en_to_zh':
            # 问英文，答中文
            print(f"\n💬 请翻译这个单词: 【{word}】")
            user_answer = input("你的回答 (输入 'hint' 看提示): ").strip()

            if user_answer.lower() == 'hint':
                print(f"💡 提示: {meaning[0]}...（有 {len(meaning)} 个字）")
                user_answer = input("你的回答: ").strip()

            correct = (user_answer == meaning)
        else:
            # 问中文，答英文
            print(f"\n💬 请写出 '{meaning}' 的英文")
            user_answer = input("你的回答 (输入 'hint' 看提示): ").strip()

            if user_answer.lower() == 'hint':
                print(f"💡 提示: {self.give_hint()}")
                user_answer = input("你的回答: ").strip()

            correct = self.check_answer(user_answer, meaning)

        # 统计结果
        self.total += 1

        if correct:
            self.score += 1
            self.streak += 1
            if self.streak > self.max_streak:
                self.max_streak = self.streak

            print("\n✅ 正确！太棒了！")
            if self.streak >= 3:
                print(f"🔥 连续答对 {self.streak} 题！你真厉害！")
            elif self.streak >= 5:
                print(f"🌟 太厉害了！连续 {self.streak} 题！")
        else:
            self.streak = 0
            self.wrong_words[self.current_word] = meaning
            print(f"\n❌ 不太对... 正确答案是: {word} ({meaning})")

        # 显示当前成绩
        self.show_progress()

        return correct

    def show_progress(self):
        """显示当前进度"""
        accuracy = (self.score / self.total * 100) if self.total > 0 else 0

        print("\n📊 当前成绩:")
        print(f"  正确: {self.score}/{self.total} ({accuracy:.1f}%)")
        print(f"  连续答对: {self.streak} 次")
        print(f"  最高连续: {self.max_streak} 次")

    def show_wrong_words(self):
        """显示错题"""
        if not self.wrong_words:
            print("\n🎉 没有错题！你太棒了！")
            return

        print("\n📝 错题回顾:")
        print("=" * 50)
        for word, meaning in self.wrong_words.items():
            print(f"  {word}: {meaning}")
        print("=" * 50)

    def get_reward(self):
        """根据成绩给奖励"""
        accuracy = (self.score / self.total * 100) if self.total > 0 else 0

        rewards = []

        # 准确率奖励
        if accuracy >= 90:
            rewards.append("🏆 英语大师！准确率超过90%！")
        elif accuracy >= 80:
            rewards.append("🥈 非常棒！准确率超过80%！")
        elif accuracy >= 70:
            rewards.append("🥉 继续加油！准确率超过70%！")

        # 连对奖励
        if self.max_streak >= 10:
            rewards.append("🌟 连续答对10题以上，太厉害了！")
        elif self.max_streak >= 5:
            rewards.append("🔥 连续答对5题以上，很棒！")

        return rewards if rewards else ["💪 继续练习，会越来越好的！"]

    def play(self, rounds=10):
        """开始练习"""
        print("=" * 60)
        print("📚 何以真的英语单词练习工具")
        print("=" * 60)
        print(f"姐姐 {datetime.now().year} 年学习记录")
        print(f"本次练习: {rounds} 题")
        print("=" * 60)

        # 开始练习
        for i in range(rounds):
            self.play_round()

            # 每5题休息一下
            if (i + 1) % 5 == 0 and i + 1 < rounds:
                input("\n💤 休息一下，按回车继续...")

        # 显示最终成绩
        print("\n" + "=" * 60)
        print("🎉 练习完成！")
        print("=" * 60)

        self.show_progress()
        self.show_wrong_words()

        # 给奖励
        print("\n🎁 奖励:")
        for reward in self.get_reward():
            print(f"  {reward}")

        print("\n" + "=" * 60)
        print("下次继续加油！🚀")
        print("=" * 60)


if __name__ == "__main__":
    import sys

    # 支持自定义题数
    rounds = 10
    if len(sys.argv) > 1:
        try:
            rounds = int(sys.argv[1])
        except ValueError:
            print("题数必须是数字")
            sys.exit(1)

    # 开始游戏
    game = WordPractice()
    game.play(rounds)
