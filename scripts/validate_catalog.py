#!/usr/bin/env python3
import json
from pathlib import Path


catalog = json.loads((Path(__file__).parents[1] / "catalog/voices.json").read_text())
voices = catalog["voices"]
ids = [voice["id"] for voice in voices]

assert len(ids) == len(set(ids)), "目录存在重复音色 ID"
assert all(voice["contentType"] in {"celebrity", "human", "anime"} for voice in voices)
assert all(voice["provider"] in {"finevoice", "fish", "acgn"} for voice in voices)
assert all(voice["name"] and voice["providerVoiceId"] for voice in voices)
print(f"catalog ok: {len(voices)} voices")

