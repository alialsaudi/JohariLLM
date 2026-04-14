"""
JohariLLM :: extract.py
Extracts all user messages from a ChatGPT data export and prepares them
for Johari Window analysis with Claude Code.

Usage:
    python extract.py            # expects a RAW/ folder in the same directory
    python extract.py /path/to   # point to a folder containing conversations-XXX.json
"""

import json
import glob
import os
import sys
from datetime import datetime


def extract(raw_dir="RAW"):
    pattern = os.path.join(raw_dir, "conversations-*.json")
    files = sorted(glob.glob(pattern))

    if not files:
        print(f"No conversations-*.json files found in {raw_dir}/")
        print("Make sure you copied your ChatGPT export files into the RAW/ folder.")
        sys.exit(1)

    all_messages = []
    conv_count = 0

    for fpath in files:
        with open(fpath, encoding="utf-8") as f:
            conversations = json.load(f)

        for conv in conversations:
            conv_count += 1
            title = conv.get("title", "Untitled")
            create_time = conv.get("create_time", 0)
            mapping = conv.get("mapping", {})

            for node in mapping.values():
                msg = node.get("message")
                if not msg:
                    continue
                if msg.get("author", {}).get("role") != "user":
                    continue

                parts = msg.get("content", {}).get("parts", [])
                text_parts = [p for p in parts if isinstance(p, str)]
                text = " ".join(text_parts).strip()
                if not text:
                    continue

                all_messages.append({
                    "title": title,
                    "conv_time": create_time,
                    "msg_time": msg.get("create_time", create_time),
                    "text": text,
                })

    all_messages.sort(key=lambda m: m.get("msg_time") or m.get("conv_time") or 0)

    # Write all messages
    out_messages = "all_user_messages.json"
    with open(out_messages, "w", encoding="utf-8") as f:
        json.dump(all_messages, f, ensure_ascii=False)

    # Write title frequency index
    title_counts = {}
    for m in all_messages:
        t = m["title"]
        title_counts[t] = title_counts.get(t, 0) + 1

    out_titles = "all_titles.txt"
    with open(out_titles, "w", encoding="utf-8") as f:
        for title, count in sorted(title_counts.items(), key=lambda x: -x[1]):
            f.write(f"{count}\t{title}\n")

    # Date range
    times = [m["msg_time"] for m in all_messages if m.get("msg_time")]
    if times:
        earliest = datetime.fromtimestamp(min(times)).strftime("%Y-%m-%d")
        latest = datetime.fromtimestamp(max(times)).strftime("%Y-%m-%d")
    else:
        earliest = latest = "unknown"

    print(f"Done.")
    print(f"  Conversations : {conv_count}")
    print(f"  User messages : {len(all_messages)}")
    print(f"  Date range    : {earliest} to {latest}")
    print(f"  Output        : {out_messages} ({os.path.getsize(out_messages) / 1048576:.1f} MB)")
    print(f"                  {out_titles}")
    print()
    print("Next step: open Claude Code in this folder and paste the prompt from PROMPT.md")


if __name__ == "__main__":
    raw = sys.argv[1] if len(sys.argv) > 1 else "RAW"
    extract(raw)
