#!/usr/bin/env python3
"""
何以真的唐诗宋词学习工具
学习中国古典诗词，背诵、欣赏、理解
"""

import random
from datetime import datetime

# 唐诗数据库
POEMS_TANG = {
    # 李白
    "静夜思": {
        "author": "李白",
        "dynasty": "唐",
        "content": [
            "床前明月光，",
            "疑是地上霜。",
            "举头望明月，",
            "低头思故乡。"
        ],
        "translation": "明亮的月光洒在床前的窗户纸上，好像地上泛起了一层霜。我禁不住抬起头来，看那天窗外空中的一轮明月，不由得低头沉思，想起远方的家乡。",
        "keywords": ["思乡", "月亮", "静夜"]
    },
    "望庐山瀑布": {
        "author": "李白",
        "dynasty": "唐",
        "content": [
            "日照香炉生紫烟，",
            "遥看瀑布挂前川。",
            "飞流直下三千尺，",
            "疑是银河落九天。"
        ],
        "translation": "阳光照耀下的香炉峰升起紫色的云烟，远远望去瀑布像一条白练挂在山前。水流从三千尺的高处飞泻而下，好像是璀璨的银河水从天而降。",
        "keywords": ["瀑布", "庐山", "壮丽"]
    },
    "早发白帝城": {
        "author": "李白",
        "dynasty": "唐",
        "content": [
            "朝辞白帝彩云间，",
            "千里江陵一日还。",
            "两岸猿声啼不住，",
            "轻舟已过万重山。"
        ],
        "translation": "清晨辞别彩云间的白帝城，千里之遥的江陵一天之内就能到达。两岸猿声还没有停止，轻快的小船已经驶过了万重山峦。",
        "keywords": ["快船", "长江", "轻松"]
    },

    # 杜甫
    "春望": {
        "author": "杜甫",
        "dynasty": "唐",
        "content": [
            "国破山河在，",
            "城春草木深。",
            "感时花溅泪，",
            "恨别鸟惊心。",
            "烽火连三月，",
            "家书抵万金。",
            "白头搔更短，",
            "浑欲不胜簪。"
        ],
        "translation": "国都沦陷只有山河依旧，春天来临城空人稀。感伤时局见到花开也会流泪，怨恨别离听到鸟鸣也感到惊心。战火连续三个月不熄，家书难得抵得上万两黄金。白头发越挠越稀疏，简直要插不上簪子了。",
        "keywords": ["忧国", "思乡", "战乱"]
    },
    "登高": {
        "author": "杜甫",
        "dynasty": "唐",
        "content": [
            "风急天高猿啸哀，",
            "渚清沙白鸟飞回。",
            "无边落木萧萧下，",
            "不尽长江滚滚来。",
            "万里悲秋常作客，",
            "百年多病独登台。",
            "艰难苦恨繁霜鬓，",
            "潦倒新停浊酒杯。"
        ],
        "translation": "天高风急猿声悲哀，渚清沙白鸟儿飞回。无边无际的树木萧萧落下，无穷无尽的长江滚滚而来。万里悲秋常作异乡客，百年多病独自登上高台。艰难苦恨头发变白，潦倒新停浊酒杯。",
        "keywords": ["悲秋", "登高", "人生"]
    },

    # 王之涣
    "登鹳雀楼": {
        "author": "王之涣",
        "dynasty": "唐",
        "content": [
            "白日依山尽，",
            "黄河入海流。",
            "欲穷千里目，",
            "更上一层楼。"
        ],
        "translation": "太阳依傍山峦渐渐下沉，黄河奔腾向大海滚滚东流。要想看到更远的地方，就要再上一层楼。",
        "keywords": ["登高", "志向", "视野"]
    },

    # 孟浩然
    "春晓": {
        "author": "孟浩然",
        "dynasty": "唐",
        "content": [
            "春眠不觉晓，",
            "处处闻啼鸟。",
            "夜来风雨声，",
            "花落知多少。"
        ],
        "translation": "春夜里贪睡不知不觉天就亮了，到处都能听见鸟儿的啼鸣。回想昨夜的阵阵风雨声，不知道吹落了多少娇美的春花。",
        "keywords": ["春天", "鸟鸣", "落花"]
    },

    # 白居易
    "赋得古原草送别": {
        "author": "白居易",
        "dynasty": "唐",
        "content": [
            "离离原上草，",
            "一岁一枯荣。",
            "野火烧不尽，",
            "春风吹又生。",
            "远芳侵古道，",
            "晴翠接荒城。",
            "又送王孙去，",
            "萋萋满别情。"
        ],
        "translation": "原野上茂盛的青草，每年都会枯萎又繁荣。野火不能烧尽它，春风一吹它又重新生长。远处的芳草侵入古道，晴日的翠色连接着荒城。又一次送别友人离去，茂盛的青草充满了离别的情感。",
        "keywords": ["草", "送别", "生命力"]
    },

    # 杜牧
    "清明": {
        "author": "杜牧",
        "dynasty": "唐",
        "content": [
            "清明时节雨纷纷，",
            "路上行人欲断魂。",
            "借问酒家何处有？",
            "牧童遥指杏花村。"
        ],
        "translation": "清明节细雨纷纷飘洒，路上的行人个个神情凄迷，仿佛丢了魂。向人询问酒家哪里有？牧童远远地指了指杏花深处的村庄。",
        "keywords": ["清明", "雨", "酒家"]
    }
}

# 宋词数据库
POEMS_SONG = {
    # 苏轼
    "水调歌头·明月几时有": {
        "author": "苏轼",
        "dynasty": "宋",
        "content": [
            "明月几时有？把酒问青天。",
            "不知天上宫阙，今夕是何年。",
            "我欲乘风归去，又恐琼楼玉宇，",
            "高处不胜寒。",
            "起舞弄清影，何似在人间。",
            "",
            "转朱阁，低绮户，照无眠。",
            "不应有恨，何事长向别时圆？",
            "人有悲欢离合，月有阴晴圆缺，",
            "此事古难全。",
            "但愿人长久，千里共婵娟。"
        ],
        "translation": "明月什么时候出现的？我举起酒杯质问青天。不知道天上的宫殿，今晚是哪一年。我想驾着风回到天上去，又怕那里的琼楼玉宇太高了，经受不住寒冷。起舞与自己的清影相伴，哪像在人间。",
        "keywords": ["明月", "思亲", "人生"]
    },
    "念奴娇·赤壁怀古": {
        "author": "苏轼",
        "dynasty": "宋",
        "content": [
            "大江东去，浪淘尽，千古风流人物。",
            "故垒西边，人道是，三国周郎赤壁。",
            "乱石穿空，惊涛拍岸，卷起千堆雪。",
            "江山如画，一时多少豪杰。",
            "",
            "遥想公瑾当年，小乔初嫁了，雄姿英发。",
            "羽扇纶巾，谈笑间，樯橹灰飞烟灭。",
            "故国神游，多情应笑我，早生华发。",
            "人生如梦，一尊还酹江月。"
        ],
        "translation": "大江向东流去，浪涛洗尽了千古风流人物。旧垒的西边，人们说那是三国周瑜的赤壁。乱石直插云霄，惊涛拍打着江岸，卷起千堆雪。江山如画，一时出现了多少豪杰。遥想当年的周瑜，小乔刚刚嫁给他，他英姿雄健。手摇羽扇头戴纶巾，谈笑之间，强敌的战船就化为灰烬。故国神游，该笑我太多情，过早地生出了白发。人生就像一场梦，倒一杯酒祭奠江上的明月。",
        "keywords": ["怀古", "赤壁", "豪放"]
    },

    # 李清照
    "如梦令·昨夜雨疏风骤": {
        "author": "李清照",
        "dynasty": "宋",
        "content": [
            "昨夜雨疏风骤，浓睡不消残酒。",
            "试问卷帘人，却道海棠依旧。",
            "知否，知否？应是绿肥红瘦。"
        ],
        "translation": "昨夜雨点稀疏，晚风急猛，虽然睡了一夜，仍有余醉未消。试着问卷帘的侍女，她却说海棠花依然如旧。知道吗？知道吗？应是绿叶茂盛，红花凋零。",
        "keywords": ["海棠", "惜花", "女子"]
    },
    "声声慢·寻寻觅觅": {
        "author": "李清照",
        "dynasty": "宋",
        "content": [
            "寻寻觅觅，冷冷清清，凄凄惨惨戚戚。",
            "乍暖还寒时候，最难将息。",
            "三杯两盏淡酒，怎敌他、晚来风急！",
            "雁过也，正伤心，却是旧时相识。",
            "",
            "满地黄花堆积，憔悴损，如今有谁堪摘？",
            "守着窗儿，独自怎生得黑！",
            "梧桐更兼细雨，到黄昏、点点滴滴。",
            "这次第，怎一个愁字了得！"
        ],
        "translation": "寻找着什么，四周冷冷清清，感到凄凉悲惨。忽冷忽热的时节，最难调养身体。喝了几杯淡酒，怎么抵挡得住傍晚的急风！大雁飞过，正伤心，原来是旧时的相识。满地堆积的菊花，已憔悴，如今还有谁去摘呢？守着窗户，独自一人怎么熬到天黑！梧桐叶上细雨声，一直滴到黄昏。这种情景，一个愁字怎么能概括！",
        "keywords": ["愁", "孤独", "晚年"]
    },

    # 辛弃疾
    "青玉案·元夕": {
        "author": "辛弃疾",
        "dynasty": "宋",
        "content": [
            "东风夜放花千树，更吹落，星如雨。",
            "宝马雕车香满路。",
            "凤箫声动，玉壶光转，一夜鱼龙舞。",
            "",
            "蛾儿雪柳黄金缕，笑语盈盈暗香去。",
            "众里寻他千百度，蓦然回首，那人却在，灯火阑珊处。"
        ],
        "translation": "东风吹开千树花，又吹落，像星星如雨。装饰华丽的马车香气充满道路。凤箫声声转动，玉壶光流转，整夜鱼龙灯飞舞。戴着蛾儿雪柳黄金饰的佳人，笑语盈盈带着暗香离去。在人群中寻找他千百次，蓦然回首，那人却在灯火稀疏的地方。",
            "keywords": ["元夕", "寻找", "爱情"]
    },

    # 陆游
    "钗头凤": {
        "author": "陆游",
        "dynasty": "宋",
        "content": [
            "红酥手，黄縢酒，满城春色宫墙柳。",
            "东风恶，欢情薄。",
            "一怀愁绪，几年离索。",
            "错，错，错。",
            "",
            "春如旧，人空瘦，泪痕红浥鲛绡透。",
            "桃花落，闲池阁。",
            "山盟虽在，锦书难托。",
            "莫，莫，莫！"
        ],
        "translation": "红润的手，黄封酒，满城春色和宫墙边的柳树。东风凶猛，欢乐时光短暂。满怀愁绪，几年分离。错，错，错。春天像以前一样，人却消瘦了，泪痕浸透了手帕。桃花飘落，安静的池阁。山盟海誓还在，但锦书难以寄托。莫，莫，莫！",
        "keywords": ["爱情", "悔恨", "离别"]
    }
}

# 唐宋八大家散文
ESSAYS = {
    "醉翁亭记": {
        "author": "欧阳修",
        "dynasty": "宋",
        "excerpt": "醉翁之意不在酒，在乎山水之间也。",
        "explanation": "醉翁的情趣不在酒上，而在山水之间。"
    },
    "岳阳楼记": {
        "author": "范仲淹",
        "dynasty": "宋",
        "excerpt": "不以物喜，不以己悲；居庙堂之高则忧其民；处江湖之远则忧其君。",
        "explanation": "不因外物的好坏和自己的得失而感到欢喜或悲伤；在朝廷做官就为百姓担忧；在偏远的地方做官就为国君担忧。"
    },
    "赤壁赋": {
        "author": "苏轼",
        "dynasty": "宋",
        "excerpt": "寄蜉蝣于天地，渺沧海之一粟。",
        "explanation": "像蜉蝣一样寄居在天地之间，渺小得像大海中的一粒粟。"
    },
    "小石潭记": {
        "author": "柳宗元",
        "dynasty": "唐",
        "excerpt": "潭中鱼可百许头，皆若空游无所依。",
        "explanation": "潭中的鱼大约有一百多条，都像在空中游动，没有什么依靠。"
    }
}


class PoetryLearning:
    def __init__(self):
        self.score = 0
        self.streak = 0
        self.current_poem = None
        self.current_type = None

    def show_poem(self, poem_data):
        """展示诗词内容"""
        print("\n" + "=" * 60)
        print(f"《{self.current_poem}》 - {poem_data['author']}（{poem_data['dynasty']}）")
        print("=" * 60)
        print("\n📜 原文：")
        for line in poem_data['content']:
            print(f"  {line}")
        print(f"\n📖 译文：\n  {poem_data['translation']}")
        print(f"\n🏷️  关键词：{', '.join(poem_data['keywords'])}")

    def learn_tang(self):
        """学习唐诗"""
        self.current_type = "唐诗"
        self.current_poem = random.choice(list(POEMS_TANG.keys()))
        self.show_poem(POEMS_TANG[self.current_poem])

    def learn_song(self):
        """学习宋词"""
        self.current_type = "宋词"
        self.current_poem = random.choice(list(POEMS_SONG.keys()))
        self.show_poem(POEMS_SONG[self.current_poem])

    def learn_essay(self):
        """学习唐宋八大家散文"""
        self.current_type = "散文"
        self.current_poem = random.choice(list(ESSAYS.keys()))
        data = ESSAYS[self.current_poem]

        print("\n" + "=" * 60)
        print(f"《{self.current_poem}》 - {data['author']}（{data['dynasty']}）")
        print("=" * 60)
        print(f"\n📜 原文：\n  {data['excerpt']}")
        print(f"\n📖 解析：\n  {data['explanation']}")

    def test_memory(self):
        """测试记忆 - 背诵"""
        if not self.current_poem:
            print("❌ 请先学习一首诗词")
            return

        if self.current_type == "散文":
            data = ESSAYS[self.current_poem]
            print(f"\n📝 请背诵：{data['excerpt']}")
        else:
            if self.current_type == "唐诗":
                data = POEMS_TANG[self.current_poem]
            else:
                data = POEMS_SONG[self.current_poem]

            print(f"\n📝 请背诵：《{self.current_poem}》")
            print("（输入诗词的任意一句即可）")

        answer = input("\n你的回答: ").strip()

        # 简单判断：回答是否包含诗词中的关键词
        is_correct = False
        for line in data['content'] if 'content' in data else [data['excerpt']]:
            if answer in line:
                is_correct = True
                break

        if is_correct:
            print("✅ 正确！太棒了！")
            self.score += 1
            self.streak += 1
        else:
            print("❌ 不太对，继续加油！")
            self.streak = 0

        self.show_progress()

    def show_progress(self):
        """显示学习进度"""
        print(f"\n📊 学习进度: 得分 {self.score} | 连对 {self.streak} 次")

    def daily_poem(self):
        """每日一诗"""
        print("\n" + "=" * 60)
        print("📅 今日诗词 - " + datetime.now().strftime("%Y年%m月%d日"))
        print("=" * 60)

        # 随机选择一首
        poem_type = random.choice(["唐诗", "宋词", "散文"])

        if poem_type == "唐诗":
            self.learn_tang()
        elif poem_type == "宋词":
            self.learn_song()
        else:
            self.learn_essay()

        print("\n💡 学习建议：多读几遍，试着背诵下来！")

    def search_by_keyword(self, keyword):
        """根据关键词搜索诗词"""
        results = []

        # 搜索唐诗
        for title, data in POEMS_TANG.items():
            if keyword in title or keyword in data['author'] or any(keyword in k for k in data['keywords']):
                results.append((title, data, "唐诗"))

        # 搜索宋词
        for title, data in POEMS_SONG.items():
            if keyword in title or keyword in data['author'] or any(keyword in k for k in data['keywords']):
                results.append((title, data, "宋词"))

        # 搜索散文
        for title, data in ESSAYS.items():
            if keyword in title or keyword in data['author']:
                results.append((title, data, "散文"))

        return results

    def search(self):
        """搜索功能"""
        print("\n🔍 搜索诗词")
        keyword = input("输入关键词（题目、作者、主题）: ").strip()

        results = self.search_by_keyword(keyword)

        if not results:
            print("❌ 没有找到相关诗词")
            return

        print(f"\n找到 {len(results)} 首诗词：\n")
        for title, data, ptype in results:
            print(f"  [{ptype}] 《{title}》- {data['author']}")

        # 选择一首查看
        choice = input("\n输入序号查看完整内容（或直接回车取消）: ").strip()
        if choice.isdigit() and 1 <= int(choice) <= len(results):
            title, data, ptype = results[int(choice) - 1]
            self.current_type = ptype
            self.current_poem = title

            if ptype == "散文":
                print("\n" + "=" * 60)
                print(f"《{title}》- {data['author']}（{data['dynasty']}）")
                print("=" * 60)
                print(f"\n📜 原文：\n  {data['excerpt']}")
                print(f"\n📖 解析：\n  {data['explanation']}")
            else:
                self.show_poem(data)

    def run(self):
        """运行诗词学习工具"""
        print("=" * 60)
        print("📚 何以真的唐诗宋词学习工具")
        print("=" * 60)
        print("品味中国古典文学之美")
        print("=" * 60)

        while True:
            print("\n📖 请选择：")
            print("  1. 学习唐诗")
            print("  2. 学习宋词")
            print("  3. 学习散文（唐宋八大家）")
            print("  4. 每日一诗")
            print("  5. 搜索诗词")
            print("  6. 测试记忆")
            print("  0. 退出")

            choice = input("\n你的选择: ").strip()

            if choice == "1":
                self.learn_tang()
            elif choice == "2":
                self.learn_song()
            elif choice == "3":
                self.learn_essay()
            elif choice == "4":
                self.daily_poem()
            elif choice == "5":
                self.search()
            elif choice == "6":
                self.test_memory()
            elif choice == "0":
                print("\n再见！继续学习中国古典文学 📚")
                break
            else:
                print("❌ 无效选择，请重新输入")


if __name__ == "__main__":
    learner = PoetryLearning()
    learner.run()
