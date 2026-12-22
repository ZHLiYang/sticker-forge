#!/usr/bin/env python3
"""Deterministic preset -> sticker-pack prompt translator.

One structured character spec in, a full sticker pack out: every sticker
prompt repeats the same consistency anchor (character appearance, art
style, palette, outline) so the whole set reads as one character, and
only the expression, pose and speech-bubble text change per sticker.

Usage:
    python3 scripts/build_prompt.py --list
    python3 scripts/build_prompt.py --list --type animal
    python3 scripts/build_prompt.py --search cat
    python3 scripts/build_prompt.py --search 猫
    python3 scripts/build_prompt.py --preset mochi-cat --platform telegram
    python3 scripts/build_prompt.py --preset mochi-cat --format json
    python3 scripts/build_prompt.py --random --seed 42
"""
import argparse
import json
import pathlib
import random
import sys

ROOT = pathlib.Path(__file__).resolve().parent.parent
PRESETS = ROOT / "skills/sticker-forge/assets/presets.json"

# ---------------------------------------------------------------------------
# Expression sets: (key, emotion, text_zh, text_en, pose)
# ---------------------------------------------------------------------------

def _e(key, emotion, zh, en, pose):
    return {"key": key, "emotion": emotion, "text_zh": zh,
            "text_en": en, "pose": pose}

EXPRESSION_SETS = {
    "daily16": [
        _e("hello", "cheerful greeting", "你好呀", "Hi there!", "waving one paw"),
        _e("thanks", "grateful", "谢谢你", "Thank you!", "bowing slightly with paws together"),
        _e("ok", "agreeing", "好的", "OK!", "giving a thumbs up"),
        _e("love", "affectionate", "喜欢你", "Love you", "holding a small heart"),
        _e("laugh", "laughing hard", "哈哈哈", "Hahaha", "laughing with eyes closed"),
        _e("cry", "crying sadly", "呜呜呜", "Sob sob", "tears streaming, droopy ears"),
        _e("angry", "puffed-up angry", "哼！", "Hmph!", "arms crossed, cheeks puffed"),
        _e("sleepy", "sleepy", "好困", "So sleepy", "yawning, half-closed eyes"),
        _e("surprised", "shocked surprise", "哇！", "Wow!", "paws on cheeks, mouth open"),
        _e("shy", "shy blushing", "嘿嘿", "Hehe", "blushing, paws fidgeting"),
        _e("proud", "proud", "我超棒", "I'm great", "chest out, sparkles around"),
        _e("tired", "exhausted", "累了", "I'm tired", "slumped over, flat on the ground"),
        _e("eat", "happily eating", "干饭啦", "Time to eat!", "holding a rice bowl"),
        _e("bye", "saying goodbye", "拜拜", "Bye bye", "waving with a small backpack"),
        _e("please", "pleading", "拜托啦", "Please~", "puppy eyes, paws clasped"),
        _e("goodnight", "sleepy goodnight", "晚安", "Good night", "hugging a pillow, crescent moon"),
    ],
    "work16": [
        _e("morning", "energetic morning", "早安打工人", "Morning!", "holding a coffee cup"),
        _e("working", "focused working", "工作中", "Working on it", "typing on a tiny laptop"),
        _e("meeting", "in a meeting", "开会中", "In a meeting", "wearing headphones, nodding"),
        _e("deadline", "panicking at deadline", "要截止了", "Deadline!", "sweating, holding a clock"),
        _e("done", "task completed", "搞定！", "Done!", "raising both paws in victory"),
        _e("bug", "confused by a bug", "有bug", "It's a bug", "staring at a magnifying glass"),
        _e("coffee", "needing coffee", "续命咖啡", "Coffee please", "hugging an oversized coffee cup"),
        _e("slacking", "secretly slacking", "摸鱼中", "Slacking", "fishing with a tiny rod"),
        _e("overtime", "working overtime", "加班中", "Overtime...", "dark circles, desk lamp"),
        _e("payday", "happy payday", "发工资啦", "Payday!", "holding a money bag, sparkles"),
        _e("weekend", "weekend joy", "周末啦", "Weekend!", "wearing sunglasses, beach umbrella"),
        _e("monday", "monday dread", "周一了", "Monday...", "face down on desk"),
        _e("idea", "having an idea", "有想法了", "Idea!", "light bulb above head"),
        _e("received", "message received", "收到", "Got it", "saluting"),
        _e("later", "talk later", "稍等一下", "One moment", "holding up one paw"),
        _e("offwork", "leaving work", "下班啦", "Off work!", "running with a briefcase"),
    ],
    "festive16": [
        _e("newyear", "celebrating new year", "新年快乐", "Happy New Year!", "holding a red envelope"),
        _e("birthday", "birthday celebration", "生日快乐", "Happy Birthday!", "wearing a party hat, cake"),
        _e("christmas", "christmas joy", "圣诞快乐", "Merry Christmas!", "wearing a santa hat"),
        _e("halloween", "halloween playful", "不给糖就捣蛋", "Trick or treat!", "holding a pumpkin bucket"),
        _e("valentine", "valentine sweet", "情人节快乐", "Happy Valentine's!", "holding chocolates"),
        _e("midautumn", "mid-autumn festival", "中秋快乐", "Happy Mid-Autumn!", "holding a mooncake under the moon"),
        _e("spring", "spring outing", "春天来啦", "Spring is here!", "surrounded by cherry blossoms"),
        _e("summer", "summer fun", "夏天快乐", "Hello summer!", "holding an ice cream"),
        _e("congrats", "congratulating", "恭喜恭喜", "Congrats!", "throwing confetti"),
        _e("goodluck", "wishing luck", "好运连连", "Good luck!", "holding a four-leaf clover"),
        _e("rich", "wishing prosperity", "恭喜发财", "Prosperity!", "holding gold ingots"),
        _e("health", "wishing health", "身体健康", "Stay healthy!", "doing morning exercises"),
        _e("exam", "exam encouragement", "考试加油", "Good luck on the exam!", "holding a pencil, determined"),
        _e("travel", "travel excitement", "出发啦", "Let's go!", "pulling a suitcase"),
        _e("party", "partying", "嗨起来", "Party time!", "dancing with streamers"),
        _e("gift", "giving a gift", "送你礼物", "A gift for you", "holding a wrapped gift box"),
    ],
    "sweet16": [
        _e("missyou", "missing someone", "想你了", "Miss you", "hugging a phone"),
        _e("hug", "offering a hug", "抱抱", "Hug?", "arms wide open"),
        _e("kiss", "blowing a kiss", "么么哒", "Mwah!", "blowing a heart kiss"),
        _e("cute", "acting cute", "人家超可爱", "I'm cute", "tilting head, sparkly eyes"),
        _e("jealous", "jealous pout", "吃醋了", "Jealous...", "pouting, side glance"),
        _e("waiting", "waiting patiently", "等你哦", "Waiting for you", "sitting and swinging feet"),
        _e("together", "wanting company", "一起嘛", "Together?", "holding two drinks"),
        _e("proudofyou", "proud of partner", "你最棒了", "You're the best", "giving a gold medal"),
        _e("comfort", "comforting", "不哭不哭", "There there", "patting gently"),
        _e("sweetdream", "sweet dreams", "做个好梦", "Sweet dreams", "sleeping on a cloud"),
        _e("morninglove", "loving morning", "早安呀", "Morning, love", "holding a breakfast tray"),
        _e("blush", "blushing hard", "脸红了", "Blushing", "covering face with paws"),
        _e("heart", "full of love", "满心是你", "All my heart", "heart-shaped eyes"),
        _e("clingy", "clingy", "贴贴", "Cuddle", "rubbing cheek affectionately"),
        _e("sorry", "apologizing cutely", "对不起嘛", "Sorry...", "droopy ears, teary eyes"),
        _e("forever", "promising forever", "一直陪你", "Always with you", "holding a pinky promise"),
    ],
    "meme16": [
        _e("speechless", "speechless", "无语了", "Speechless", "blank stare, ellipsis above head"),
        _e("whatever", "whatever attitude", "随便吧", "Whatever", "shrugging"),
        _e("shocked", "mind blown", "震惊！", "Shocked!", "jaw dropped"),
        _e("awkward", "awkward smile", "尴尬而不失礼貌", "Awkward...", "forced smile, sweat drop"),
        _e("lyingflat", "lying flat giving up", "躺平了", "Lying flat", "lying flat like a pancake"),
        _e("involution", "competitive grind", "卷起来", "Grind mode", "running on a hamster wheel"),
        _e("richdream", "dreaming of wealth", "想暴富", "Want to be rich", "daydreaming of gold coins"),
        _e("diet", "dieting struggle", "减肥中", "On a diet", "staring at a salad, drooling at cake"),
        _e("phone", "phone addict", "刷手机中", "Scrolling", "glued to a phone screen"),
        _e("late", "running late", "要迟到了", "I'm late!", "sprinting with toast in mouth"),
        _e("broke", "broke wallet", "没钱了", "Broke...", "empty wallet, moth flying out"),
        _e("full", "stuffed full", "吃撑了", "So full", "round belly, patting it"),
        _e("cold", "freezing cold", "冻成狗", "Freezing!", "wrapped in a blanket, shivering"),
        _e("hot", "melting hot", "热化了", "Melting...", "melting like ice cream"),
        _e("confused", "totally confused", "一脸懵", "Confused", "question marks around head"),
        _e("zen", "zen calm", "心如止水", "Inner peace", "meditating lotus pose"),
    ],
}

# ---------------------------------------------------------------------------
# Platform specs (public, generic; always defer to official docs)
# ---------------------------------------------------------------------------

PLATFORMS = {
    "telegram": {
        "name": "Telegram",
        "canvas": "512x512 px (one side exactly 512, the other 512 or less)",
        "format": "PNG or WebP (static); WebM for video stickers",
        "background": "transparent",
        "notes": "Upload via the @Stickers bot; keep a small transparent margin.",
    },
    "whatsapp": {
        "name": "WhatsApp",
        "canvas": "512x512 px exactly",
        "format": "WebP, static sticker at most 100 KB",
        "background": "transparent",
        "notes": "Packs need at least 3 stickers; a 96x96 tray icon is required.",
    },
    "line": {
        "name": "LINE",
        "canvas": "up to 370x320 px (main image 240x240, tab image 96x74)",
        "format": "PNG with transparency",
        "background": "transparent",
        "notes": "Sets of 8/16/24/32/40; review required on LINE Creators Market.",
    },
}

# ---------------------------------------------------------------------------
# Core
# ---------------------------------------------------------------------------

def load_presets(path=PRESETS):
    with open(path, encoding="utf-8") as fh:
        data = json.load(fh)
    return data["presets"] if isinstance(data, dict) else data


def consistency_anchor(preset):
    """The repeated character description that keeps a pack coherent."""
    palette = ", ".join(preset["palette"])
    return (
        f"{preset['appearance']}, {preset['art_style']} style, "
        f"colour palette of {palette}, {preset['line_style']}, "
        f"{preset['outline']}, {preset['background']}"
    )


def sticker_prompt(preset, expression):
    lang = preset.get("text_language", "bilingual")
    if lang == "zh":
        text = expression["text_zh"]
    elif lang == "en":
        text = expression["text_en"]
    else:
        text = f"{expression['text_zh']} / {expression['text_en']}"
    bubble = preset.get("bubble_style", "rounded speech bubble")
    return (
        f"Chat sticker of {consistency_anchor(preset)}, "
        f"{expression['emotion']} expression, {expression['pose']}, "
        f"single character centred, full body, clean silhouette, "
        f"{bubble} with the text \"{text}\" in bold rounded lettering, "
        f"no watermark, no extra characters"
    )


def build_pack(preset, platform=None):
    expressions = EXPRESSION_SETS[preset["expression_set"]]
    pack = {
        "preset": preset["id"],
        "name_en": preset["name_en"],
        "name_zh": preset["name_zh"],
        "expression_set": preset["expression_set"],
        "sticker_count": len(expressions),
        "consistency_anchor": consistency_anchor(preset),
        "stickers": [
            {
                "key": e["key"],
                "emotion": e["emotion"],
                "text_zh": e["text_zh"],
                "text_en": e["text_en"],
                "prompt": sticker_prompt(preset, e),
            }
            for e in expressions
        ],
    }
    if platform:
        pack["platform"] = {"id": platform, **PLATFORMS[platform]}
    return pack


def find_preset(presets, preset_id):
    for p in presets:
        if p["id"] == preset_id:
            return p
    return None


def search_presets(presets, keyword):
    kw = keyword.lower()
    hits = []
    for p in presets:
        haystack = " ".join([
            p["id"], p["name_en"], p["name_zh"], p["character_type"],
            p["species_or_role"], p["art_style"], p["expression_set"],
        ]).lower()
        if kw in haystack:
            hits.append(p)
    return hits


def render_pack_text(pack):
    lines = [
        f"# {pack['name_en']} / {pack['name_zh']} ({pack['preset']})",
        f"Expression set: {pack['expression_set']} · {pack['sticker_count']} stickers",
        f"Consistency anchor: {pack['consistency_anchor']}",
    ]
    if "platform" in pack:
        pf = pack["platform"]
        lines += [
            f"Platform: {pf['name']} · canvas {pf['canvas']} · {pf['format']}",
            f"Background: {pf['background']} · {pf['notes']}",
        ]
    lines.append("")
    for i, s in enumerate(pack["stickers"], 1):
        lines.append(f"{i:02d}. [{s['key']}] {s['text_zh']} / {s['text_en']}")
        lines.append(f"    {s['prompt']}")
    return "\n".join(lines)


def main(argv=None):
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--list", action="store_true", help="list presets")
    parser.add_argument("--type", dest="type", help="filter --list by character_type")
    parser.add_argument("--search", metavar="KEYWORD", help="search id/name/type (EN/中文)")
    parser.add_argument("--preset", metavar="ID", help="build a pack for this preset")
    parser.add_argument("--random", action="store_true", help="pick a random preset")
    parser.add_argument("--seed", type=int, help="seed for --random (reproducible)")
    parser.add_argument("--platform", choices=sorted(PLATFORMS),
                        help="attach platform size/format spec")
    parser.add_argument("--format", choices=["text", "json"], default="text")
    args = parser.parse_args(argv)

    presets = load_presets()

    if args.list:
        rows = presets
        if args.type:
            rows = [p for p in presets if p["character_type"] == args.type]
            if not rows:
                types = sorted({p["character_type"] for p in presets})
                print(f"No presets of type '{args.type}'. Available: {', '.join(types)}",
                      file=sys.stderr)
                return 1
        for p in rows:
            print(f"{p['id']:<28} {p['name_en']} / {p['name_zh']} "
                  f"[{p['character_type']}, {p['expression_set']}]")
        print(f"\n{len(rows)} preset(s)")
        return 0

    if args.search:
        hits = search_presets(presets, args.search)
        if not hits:
            print(f"No preset matches '{args.search}' / 没有匹配「{args.search}」的预设",
                  file=sys.stderr)
            return 1
        for p in hits:
            print(f"{p['id']:<28} {p['name_en']} / {p['name_zh']}")
        return 0

    preset = None
    if args.preset:
        preset = find_preset(presets, args.preset)
        if preset is None:
            print(f"Unknown preset '{args.preset}'. Run --list to see ids.",
                  file=sys.stderr)
            return 1
    elif args.random:
        preset = random.Random(args.seed).choice(presets)

    if preset is None:
        parser.print_help()
        return 2

    pack = build_pack(preset, platform=args.platform)
    if args.format == "json":
        print(json.dumps(pack, ensure_ascii=False, indent=2))
    else:
        print(render_pack_text(pack))
    return 0


if __name__ == "__main__":
    sys.exit(main())
