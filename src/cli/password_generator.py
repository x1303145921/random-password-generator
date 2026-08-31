# -*- coding: utf-8 -*-
"""
随机密码生成器 · Python 增强版 v2
在 v1 基础上新增：
  1. 密码短语模式（随机中/英文单词组合，好记难猜）
  2. 生成后可选保存为 txt（文件名、存放文件夹均由你指定）
  3. 命令行参数全支持

用法：
  交互模式：  python password_generator.py
  参数模式：  python password_generator.py -l 16 -u -d -s -n 5 --copy
              python password_generator.py --phrase -w 4 --lang zh --save --dir D:\我的密码
"""

import os
import sys
import secrets
import string
import argparse
from datetime import datetime

# ---- 终端颜色（Windows 10+ 自动支持）----
CYAN = "\033[96m"; GREEN = "\033[92m"; YELLOW = "\033[93m"
RED = "\033[91m"; BOLD = "\033[1m"; DIM = "\033[2m"; RESET = "\033[0m"

SETS = {
    "upper": string.ascii_uppercase,          # A-Z
    "lower": string.ascii_lowercase,          # a-z
    "digit": string.digits,                   # 0-9
    "symbol": "!@#$%^&*()-_=+[]{};:,.<>?",    # 特殊符号
}
AMBIGUOUS = "0O1lI|"  # 易混淆字符

# 词库（与网页版一致，均为好记常用词）
ZH_WORDS = "月亮 灯火 鲸鱼 海洋 星辰 微风 山谷 溪流 白云 青草 森林 雪峰 落日 晨光 彩虹 岛屿 灯塔 港湾 帆船 沙滩 贝壳 珊瑚 海豚 海鸥 燕子 黄莺 杜鹃 蜻蜓 蝴蝶 萤火 知了 蟋蟀 松鼠 刺猬 熊猫 老虎 狮子 骏马 白鹭 天鹅 孔雀 锦鲤 金鱼 乌龟 海龟 螃蟹 龙虾 蓝鲸 白鲸 海豹 企鹅 北极熊 长颈鹿 斑马 羚羊 袋鼠 考拉 树懒 猫头鹰 啄木鸟 百灵鸟 云雀 喜鹊 麻雀 鹦鹉 鸽子 老鹰 秃鹫 苍鹰 野兔 家猫 小狗 奶牛 山羊 绵羊 骆驼 狐狸 黄鼠狼 水獭 河狸 海狸 章鱼 水母 海星 海马 珊瑚礁 珍珠 琥珀 玛瑙 玉石 翡翠 水晶 钻石 黄金 白银 青铜 铁树 银杏 枫树 松树 柏树 柳树 槐树 榕树 梧桐 白杨 胡杨 红杉 竹子 梅花 菊花 荷花 莲花 玫瑰 蔷薇 桂花 茉莉 栀子 薰衣草 蒲公英 向日葵 郁金香 康乃馨".split()
EN_WORDS = "moon fire whale ocean star breeze valley river cloud grass forest snow sunset dawn rainbow island lighthouse harbor sailboat beach shell coral dolphin seagull swallow lark dragonfly butterfly firefly cicada cricket squirrel hedgehog panda tiger lion horse swan peacock koi goldfish turtle crab lobster seal penguin bear giraffe zebra antelope kangaroo koala sloth owl woodpecker sparrow parrot pigeon eagle hawk rabbit cat dog cow goat sheep camel fox otter beaver octopus jellyfish starfish seahorse pearl amber agate jade crystal diamond gold silver bronze bamboo orchid plum blossom lotus peony rose lavender dandelion sunflower tulip maple pine cedar willow elm banyan poplar river lake ocean mountain island beach desert forest meadow garden castle tower bridge lantern compass anchor helmet shield sword hammer anvil kettle teapot".split()
ZH_WORDS = list(dict.fromkeys(ZH_WORDS))
EN_WORDS = list(dict.fromkeys(EN_WORDS))
WORD_LANGS = {"zh": ZH_WORDS, "en": EN_WORDS}


def secure_choice(pool):
    """加密级随机取一个字符"""
    return pool[secrets.randbelow(len(pool))]


def build_chars(use_upper, use_lower, use_digit, use_symbol, no_ambiguous):
    """组装字符池，过滤易混淆字符并去重"""
    chars = ""
    flags = [use_upper, use_lower, use_digit, use_symbol]
    for flag, key in zip(flags, ("upper", "lower", "digit", "symbol")):
        if flag:
            pool = SETS[key]
            if no_ambiguous:
                pool = "".join(c for c in pool if c not in AMBIGUOUS)
            chars += pool
    return "".join(dict.fromkeys(chars))


def generate_password(length, chars, sets):
    """随机字符密码：保证每个选中的字符集至少出现一次"""
    parts = []
    for key in sets:
        pool = "".join(c for c in SETS[key] if c in chars)
        parts.append(secure_choice(pool))
    while len(parts) < length:
        parts.append(secure_choice(chars))
    shuffled = list(parts)
    for i in range(len(shuffled) - 1, 0, -1):
        j = secrets.randbelow(i + 1)
        shuffled[i], shuffled[j] = shuffled[j], shuffled[i]
    return "".join(shuffled)


def generate_phrase(words, lang="zh", sep="-", capital=False,
                    add_digit=True, add_symbol=False):
    """密码短语：随机单词组合"""
    pool = WORD_LANGS[lang]
    picked = [secure_choice(pool) for _ in range(words)]
    if capital and lang == "en":
        picked = [w[0].upper() + w[1:] for w in picked]
    out = sep.join(picked)
    if add_digit:
        out += str(secrets.randbelow(10))
    if add_symbol:
        out += secure_choice("!@#$%&*?")
    return out


def strength(pwd, kind, sets_count=0, pool_size=0, words=0, lang="zh",
             add_digit=False, add_symbol=False):
    """返回 (等级文字, 颜色码, 熵值)"""
    import math
    if kind == "char":
        entropy = round(len(pwd) * math.log2(max(pool_size, 1)))
        score = 0
        if len(pwd) >= 8: score += 1
        if len(pwd) >= 12: score += 1
        if len(pwd) >= 16: score += 1
        if sets_count >= 3: score += 1
        if sets_count == 4 and len(pwd) >= 12: score += 1
    else:
        entropy = round(words * math.log2(len(WORD_LANGS[lang])))
        if add_digit: entropy += round(math.log2(10))
        if add_symbol: entropy += round(math.log2(7))
        score = 0
        if words >= 4: score += 1
        if words >= 6: score += 1
        if entropy >= 35: score += 1
        if entropy >= 50: score += 1
        if entropy >= 65: score += 1
    score = min(score, 4)
    labels = [("极弱", RED), ("弱", YELLOW), ("中", YELLOW),
              ("强", GREEN), ("极强", GREEN)]
    return labels[score][0], labels[score][1], entropy


def copy_to_clipboard(text):
    """调用系统剪贴板（PowerShell），无第三方依赖"""
    try:
        import subprocess
        encoded = text.replace("'", "''")
        subprocess.run(
            ["powershell", "-NoProfile", "-Command",
             f"Set-Clipboard -Value '{encoded}'"],
            check=True, capture_output=True, timeout=10)
        return True
    except Exception:
        return False


def save_to_txt(text, name, folder=None):
    """保存到 txt：文件名、文件夹由用户指定；folder 为空则用当前目录；目录不存在自动创建"""
    if not name.strip():
        name = f"密码_{datetime.now():%Y%m%d}.txt"
    if not name.lower().endswith(".txt"):
        name += ".txt"
    folder = (folder or os.getcwd()).strip()
    try:
        os.makedirs(folder, exist_ok=True)
    except Exception as e:
        return False, f"无法创建文件夹：{e}"
    path = os.path.join(folder, name)
    if os.path.exists(path):
        return False, f"文件已存在：{path}"
    stamp = datetime.now().strftime("%Y-%m-%d %H:%M:%S")
    content = (f"我的密码\n"
               f"════════════\n"
               f"生成时间：{stamp}\n\n"
               f"{text}\n"
               f"════════════\n"
               f"⚠️ 请妥善保管此文件，用完建议删除\n")
    try:
        with open(path, "w", encoding="utf-8-sig") as f:
            f.write(content)
        return True, path
    except Exception as e:
        return False, str(e)


def ask(prompt, default=None):
    """带默认值的询问"""
    if default is not None:
        r = input(f"{prompt}（默认 {default}）：").strip()
        return r if r else default
    return input(prompt).strip()


def interactive():
    print(f"\n{BOLD}{CYAN}===== 随机密码生成器 · Python 增强版 v2 ====={RESET}")
    print(f"{DIM}加密级随机源 (secrets) · 密码不落盘 · 保存需手动确认{RESET}\n")

    mode = ask("选择模式", "1")
    while mode not in ("1", "2"):
        mode = ask(f"{RED}只能输入 1 或 2{RESET}：", "1")
    is_phrase = mode == "2"

    pwd = ""
    kind = "phrase" if is_phrase else "char"

    if is_phrase:
        # ---- 密码短语 ----
        words = ask("单词个数(3-8)", "4")
        while not words.isdigit() or not (3 <= int(words) <= 8):
            words = ask(f"{RED}请输入 3-8 的数字{RESET}：", "4")
        words = int(words)
        lang = ask("词库(zh=中文 / en=英文)", "zh").lower()
        while lang not in ("zh", "en"):
            lang = ask(f"{RED}只能输入 zh 或 en{RESET}：", "zh").lower()
        sep_map = {"-": "-", "_": "_", "空格": " ", ".": "."}
        sep = ask("分隔符(- / _ / 空格 / .)", "-")
        while sep not in sep_map:
            sep = ask(f"{RED}只能输入 - _ 空格 . 之一{RESET}：", "-")
        sep = sep_map[sep]
        capital = ask("首字母大写(仅英文)？y/n", "n").lower() in ("y", "yes", "是")
        add_digit = ask("末尾加数字？y/n", "y").lower() in ("y", "yes", "是")
        add_symbol = ask("末尾加符号？y/n", "n").lower() in ("y", "yes", "是")
        pwd = generate_phrase(words, lang, sep, capital, add_digit, add_symbol)
        params = dict(words=words, lang=lang, add_digit=add_digit, add_symbol=add_symbol)
        level, color, entropy = strength(pwd, "phrase", **params)
    else:
        # ---- 随机字符 ----
        length = ask("密码长度(建议 8-16 位)", "16")
        while not length.isdigit() or int(length) < 4:
            length = ask(f"{RED}长度不能小于 4，请输入数字{RESET}：", "16")
        length = int(length)
        use_upper = ask("是否使用大写字母？y/n", "y").lower() in ("y", "yes", "是")
        use_lower = ask("是否使用小写字母？y/n", "y").lower() in ("y", "yes", "是")
        use_digit = ask("是否使用数字？y/n", "y").lower() in ("y", "yes", "是")
        use_symbol = ask("是否使用特殊符号？y/n", "n").lower() in ("y", "yes", "是")
        selected = [k for k, v in (("upper", use_upper), ("lower", use_lower),
                                   ("digit", use_digit), ("symbol", use_symbol)) if v]
        if not selected:
            print(f"{RED}错误：至少要选择一类字符！{RESET}")
            sys.exit(1)
        no_amb = ask("排除易混淆字符(0 O 1 l I |)？y/n", "y").lower() in ("y", "yes", "是")
        batch = ask("批量生成数量(1-10)", "1")
        while not batch.isdigit() or not (1 <= int(batch) <= 10):
            batch = ask(f"{RED}请输入 1-10 的数字{RESET}：", "1")
        batch = int(batch)
        chars = build_chars(use_upper, use_lower, use_digit, use_symbol, no_amb)
        pwds = [generate_password(length, chars, selected) for _ in range(batch)]
        print(f"\n{BOLD}生成结果：{RESET}")
        for i, p in enumerate(pwds):
            level, color, entropy = strength(p, "char", len(selected), len(chars))
            print(f"  {GREEN}✅ 密码 {i+1}: {BOLD}{CYAN}{p}{RESET}"
                  f"  {DIM}(强度: {color}{level}{RESET}{DIM} · 熵 ≈ {entropy} bit){RESET}")
        if batch == 1:
            pwd = pwds[0]
        else:
            pwd = pwds[0]
            ask_copy = input("\n是否将第一个密码复制到剪贴板？y/n：").strip().lower() in ("y", "yes", "是")
            if ask_copy and copy_to_clipboard(pwd):
                print(f"{GREEN}✅ 已复制到剪贴板！{RESET}")
            return

    # 单密码结果显示
    print(f"\n{BOLD}生成结果：{RESET}")
    print(f"  {GREEN}✅ 密码: {BOLD}{CYAN}{pwd}{RESET}"
          f"  {DIM}(强度: {color}{level}{RESET}{DIM} · 熵 ≈ {entropy} bit){RESET}")

    # 复制
    ask_copy = input("\n是否复制到剪贴板？y/n：").strip().lower() in ("y", "yes", "是")
    if ask_copy and copy_to_clipboard(pwd):
        print(f"{GREEN}✅ 已复制到剪贴板！{RESET}")

    # 保存 txt
    ask_save = input("是否保存到 txt 文件？y/n：").strip().lower() in ("y", "yes", "是")
    if ask_save:
        name = ask("文件名(留空自动命名)", f"密码_{datetime.now():%Y%m%d}")
        folder = ask("存放文件夹(留空=当前目录)", "")
        ok, msg = save_to_txt(pwd, name, folder.strip())
        if ok:
            print(f"{GREEN}✅ 已保存：{msg}{RESET}")
        else:
            print(f"{RED}⚠️ 保存失败：{msg}{RESET}")


def cli(args):
    if args.phrase:
        pwd = generate_phrase(args.words, args.lang, args.sep,
                              args.capital, args.digit, args.symbol)
        params = dict(words=args.words, lang=args.lang,
                      add_digit=args.digit, add_symbol=args.symbol)
        level, color, entropy = strength(pwd, "phrase", **params)
        print(f"{pwd}\t强度:{level} 熵≈{entropy}bit")
    else:
        selected = []
        if args.upper: selected.append("upper")
        if args.lower: selected.append("lower")
        if args.digit: selected.append("digit")
        if args.symbol: selected.append("symbol")
        if not selected:
            print(f"{RED}错误：至少指定一个字符集（-u/-l/-d/-s）{RESET}")
            sys.exit(1)
        chars = build_chars(args.upper, args.lower, args.digit, args.symbol,
                            args.no_ambiguous)
        for i in range(args.number):
            pwd = generate_password(args.length, chars, selected)
            level, color, entropy = strength(pwd, "char", len(selected), len(chars))
            print(f"{pwd}\t强度:{level} 熵≈{entropy}bit")
            if args.copy and args.number == 1:
                if copy_to_clipboard(pwd):
                    print(f"{GREEN}(已复制到剪贴板){RESET}")
        if args.number == 1 and args.save:
            ok, msg = save_to_txt(pwd, args.name, args.dir)
            print(f"{GREEN}✅ 已保存：{msg}{RESET}" if ok else f"{RED}⚠️ 保存失败：{msg}{RESET}")
        return

    if args.copy:
        if copy_to_clipboard(pwd):
            print(f"{GREEN}(已复制到剪贴板){RESET}")
    if args.save:
        ok, msg = save_to_txt(pwd, args.name, args.dir)
        print(f"{GREEN}✅ 已保存：{msg}{RESET}" if ok else f"{RED}⚠️ 保存失败：{msg}{RESET}")


def main():
    if len(sys.argv) > 1:
        parser = argparse.ArgumentParser(description="随机密码生成器 v2（字符/短语双模式）")
        parser.add_argument("--phrase", action="store_true", help="密码短语模式")
        parser.add_argument("-w", "--words", type=int, default=4, help="短语单词个数 3-8")
        parser.add_argument("--lang", choices=["zh", "en"], default="zh", help="词库语言")
        parser.add_argument("--sep", choices=["-", "_", " ", "."], default="-", help="分隔符")
        parser.add_argument("--capital", action="store_true", help="短语首字母大写(英文)")
        parser.add_argument("--no-digit", dest="digit", action="store_false", help="短语不加数字")
        parser.set_defaults(digit=True)
        parser.add_argument("--symbol", action="store_true", help="短语末尾加符号")
        parser.add_argument("-l", "--length", type=int, default=16, help="字符密码长度")
        parser.add_argument("-u", "--upper", action="store_true", help="包含大写字母")
        parser.add_argument("-d", "--digit-char", dest="digit_char", action="store_true", help="包含数字")
        parser.add_argument("-s", "--symbol-char", dest="symbol_char", action="store_true", help="包含特殊符号")
        parser.add_argument("--lower", action="store_true", help="包含小写字母")
        parser.add_argument("-n", "--number", type=int, default=1, help="批量生成数量")
        parser.add_argument("--no-ambiguous", action="store_true", help="排除易混淆字符")
        parser.add_argument("--copy", action="store_true", help="复制到剪贴板")
        parser.add_argument("--save", action="store_true", help="保存到 txt")
        parser.add_argument("--name", default="", help="保存的文件名")
        parser.add_argument("--dir", default="", help="保存的文件夹路径")
        args = parser.parse_args()
        cli(args)
    else:
        interactive()


if __name__ == "__main__":
    main()
