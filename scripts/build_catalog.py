#!/usr/bin/env python3
import argparse
import json
from datetime import datetime, timezone
from pathlib import Path


GROUPS = {
    "FV音色": ("finevoice", "celebrity", "FV音色"),
    "Fish音色": ("fish", "human", "Fish音色"),
    "原神音色": ("acgn", "anime", "原神音色"),
}


def build(source):
    voices = []
    seen = set()
    for category, (provider, content_type, display_category) in GROUPS.items():
        for item in source.get(category, {}).get("list", []):
            if category == "原神音色":
                description = str(item.get("desc", ""))
                if description == "原神":
                    display_category = "原神音色"
                elif "日漫" in description:
                    display_category = "日漫音色"
                else:
                    continue
            provider_id = str(item.get("vid", "")).strip()
            name = str(item.get("name", "")).strip()
            voice_id = f"{provider}:{provider_id}"
            if not provider_id or not name or voice_id in seen:
                continue
            seen.add(voice_id)
            voices.append({
                "id": voice_id,
                "name": name,
                "provider": provider,
                "providerVoiceId": provider_id,
                "contentType": content_type,
                "avatar": str(item.get("img", "") or ""),
                "description": str(item.get("desc", "") or ""),
                "sourceCategory": display_category,
                "enabled": False,
                "sortOrder": 0,
            })
    return {
        "version": 1,
        "updatedAt": datetime.now(timezone.utc).isoformat(),
        "voices": voices,
    }


def main():
    parser = argparse.ArgumentParser()
    parser.add_argument("input", type=Path)
    parser.add_argument("output", type=Path)
    args = parser.parse_args()
    source = json.loads(args.input.read_text())
    args.output.write_text(json.dumps(build(source), ensure_ascii=False, separators=(",", ":")))


if __name__ == "__main__":
    main()
