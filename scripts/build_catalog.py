#!/usr/bin/env python3
import argparse
import json
from datetime import datetime, timezone
from pathlib import Path

GROUPS = {
    "FV音色": ("finevoice", "celebrity"),
    "Fish音色": ("fish", "human"),
    "原神音色": ("acgn", "anime"),
}

EXCLUDED_IDS = {
    "fish:6f09e7fc580a4982b8d28d9c4a71332d",
    "fish:c7f89a05aff54325b7a6b2602e179cfb",
    "fish:9964750016a5486483c79131a458ea93",
    "fish:87c67c8bd1ab46948426dd1c8727f815",
    "fish:3f6237f9186a4535a0eaa008239a3e2e",
}

ANIME_RULES = (
    ("原神", ("原神", "派蒙", "八重神子", "艾尔海森", "达达利亚", "可莉", "枫原万叶", "琴团长")),
    ("王者荣耀", ("王者荣耀",)),
    ("海贼王", ("海贼王", "路飞", "罗罗诺亚", "索隆", "娜美", "山治", "乌索普", "乔巴", "妮可·罗宾", "弗兰奇", "香克斯")),
    ("火影忍者", ("火影忍者", "漩涡鸣人", "宇智波佐助", "宇智波鼬", "卡卡西", "日向雏田", "自来也", "我爱罗")),
    ("某科学的超电磁炮", ("炮姐", "御坂美琴", "超电磁炮", "白井黑子", "食蜂操祈")),
    ("熊出没", ("光头强", "熊大", "熊二")),
    ("一人之下", ("冯宝宝", "宝儿姐", "一人之下")),
    ("国漫", ("哪吒", "敖丙")),
)

EXTRA_VOICES = (
    ("74ead5d461f94595988a861a0a03849b", "魔童降世哪吒", "哪吒·魔童降世"),
    ("8d3c6723240649ce97be02db293e0a75", "敖丙", "哪吒·魔童降世"),
    ("bc6928e29cc14d73b4e8490a5061d18e", "御姐温柔", "温柔沉稳御姐音"),
    ("0b80b51297dc4e019fcb9a9f01aa3f97", "御姐KK", "温柔平静御姐音"),
    ("d3769d8cd9ae43f7a0801561deb49e65", "御姐知性", "知性专业御姐音"),
    ("ae78cdd395c84cecb561aadb07775356", "御姐可爱", "活泼俏皮御姐音"),
    ("f24025a84bf84de299194345083494c5", "四妹（御姐）", "成熟温暖御姐音"),
    ("f66bc0eaf7034cb99517bda2a73ad9fd", "夹子音", "明亮活泼夹子音"),
)

NAME_OVERRIDES = {"acgn:460": "琴团长（原神）"}

CELEBRITY_KEYWORDS = (
    "李云龙", "刘华强", "麦克阿瑟", "蔡徐坤", "陈建斌", "高启强", "郭德纲", "雷军", "马保国",
    "马云", "特朗普", "张颂文", "赵本山", "周星驰", "甄嬛", "四郎", "孙悟空", "罗翔", "撒贝宁",
    "周杰伦", "刘德华", "成龙", "沈腾", "黄渤", "范伟", "张译", "董宇辉", "马斯克", "奥巴马",
    "拜登", "普京", "张德山",
)


def anime_category(name, description, old_category):
    text = f"{name} {description}"
    if old_category == "原神音色" or description == "原神":
        return "原神"
    for category, keywords in ANIME_RULES:
        if any(keyword in text for keyword in keywords):
            return category
    return ""


def human_category(name, description):
    text = f"{name} {description}"
    rules = (
        ("夹子·绿茶", ("夹子", "绿茶")),
        ("萝莉·幼态", ("萝莉", "幼态", "软萌", "萌妹", "童声", "小孩")),
        ("御姐", ("御姐", "霸气女", "冷艳女")),
        ("学生·主播", ("女学生", "女主播", "主播", "电台")),
        ("真人录制", ("个人录制", "真人录制", "大家好,我是", "个人声音")),
        ("方言", ("粤语", "四川", "东北", "天津", "河南", "广西", "方言", "口音")),
        ("旁白·解说", ("旁白", "解说", "新闻", "播报", "宣传", "广告")),
        ("女声", ("女声", "女生", "女孩", "姐姐", "妹妹", "甜美", "温柔女", "知性女")),
        ("男声", ("男声", "男生", "大叔", "磁性男", "青年男", "正太")),
    )
    for category, keywords in rules:
        if any(keyword in text for keyword in keywords):
            return category
    return "真人音色"


def classify(provider, name, description, old_category):
    anime = anime_category(name, description, old_category)
    if anime:
        return "anime", anime, True, 10
    if provider == "fish" and any(word in f"{name} {description}" for word in CELEBRITY_KEYWORDS):
        return "celebrity", "影视·名人", True, 20
    if provider == "fish":
        return "human", human_category(name, description), True, 50
    return "uncategorized", "待整理", False, 500


def source_rows(source):
    if isinstance(source.get("voices"), list):
        yield from source["voices"]
        return
    for old_category, (provider, content_type) in GROUPS.items():
        for item in source.get(old_category, {}).get("list", []):
            description = str(item.get("desc", "") or "")
            if old_category == "原神音色" and description != "原神" and "日漫" not in description:
                continue
            yield {
                "id": f"{provider}:{str(item.get('vid', '')).strip()}",
                "name": str(item.get("name", "")).strip(),
                "provider": provider,
                "providerVoiceId": str(item.get("vid", "")).strip(),
                "contentType": content_type,
                "avatar": str(item.get("img", "") or ""),
                "description": description,
                "sourceCategory": "原神音色" if description == "原神" else old_category,
            }


def build(source):
    voices, seen = [], set()
    extras = ({"id": f"fish:{vid}", "name": name, "provider": "fish", "providerVoiceId": vid,
               "description": description, "sourceCategory": "Fish音色"}
              for vid, name, description in EXTRA_VOICES)
    for item in (*source_rows(source), *extras):
        provider = str(item.get("provider", "")).strip().lower()
        provider_id = str(item.get("providerVoiceId", "")).strip()
        name = str(item.get("name", "")).strip()
        voice_id = str(item.get("id", "")).strip() or f"{provider}:{provider_id}"
        name = NAME_OVERRIDES.get(voice_id, name)
        if not provider or not provider_id or not name or voice_id in seen or voice_id in EXCLUDED_IDS:
            continue
        seen.add(voice_id)
        description = str(item.get("description", "") or "")
        content_type, category, enabled, sort_order = classify(provider, name, description, str(item.get("sourceCategory", "") or ""))
        source_id = ("genshin" if category == "原神" else "anime") if provider == "acgn" else provider
        voices.append({
            "id": voice_id, "name": name, "provider": provider, "providerVoiceId": provider_id,
            "contentType": content_type, "avatar": str(item.get("avatar", "") or ""),
            "description": description, "sourceCategory": category,
            "sourceId": source_id,
            "enabled": enabled, "sortOrder": sort_order,
        })
    return {"version": int(source.get("version", 0)) + 1,
            "updatedAt": datetime.now(timezone.utc).isoformat(), "voices": voices}


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("input", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    source = json.loads(args.input.read_text())
    args.output.write_text(json.dumps(build(source), ensure_ascii=False, separators=(",", ":")))


if __name__ == "__main__":
    main()
