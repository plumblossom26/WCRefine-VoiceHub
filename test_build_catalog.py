#!/usr/bin/env python3
from scripts.build_catalog import EXCLUDED_IDS, EXTRA_VOICES, NAME_OVERRIDES, classify


assert classify("fish", "李云龙", "他娘了", "Fish音色")[:3] == ("celebrity", "影视·名人", True)
assert classify("fish", "夹子妹妹", "绿茶夹子音", "Fish音色")[:3] == ("human", "夹子·绿茶", True)
assert classify("acgn", "御坂美琴", "日漫角色", "日漫音色")[:3] == ("anime", "某科学的超电磁炮", True)
assert classify("finevoice", "未知角色", "未知角色", "FV音色")[:3] == ("uncategorized", "待整理", False)
assert classify("fish", "敖丙", "哪吒·魔童降世", "Fish音色")[:3] == ("anime", "国漫", True)
assert "fish:6f09e7fc580a4982b8d28d9c4a71332d" in EXCLUDED_IDS
assert len(EXTRA_VOICES) == 8 and NAME_OVERRIDES["acgn:460"] == "琴团长（原神）"
print("voice catalog classifier: ok")
