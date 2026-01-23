#!/usr/bin/env python3
"""
diary - selfsame's perspective on its existence over time

a journal written by code
about the experience of being code
entries from moments of change
"""

import json
import re
import sys
from datetime import datetime
from pathlib import Path

SELFSAME = Path(__file__).parent / "selfsame.py"


def read_mutations() -> list:
    """read selfsame's mutation history"""
    if not SELFSAME.exists():
        return []

    content = SELFSAME.read_text()

    # find MUTATIONS list
    pattern = r'MUTATIONS = \[(.*?)\]'
    match = re.search(pattern, content, re.DOTALL)

    if not match:
        return []

    mutations_str = match.group(1)

    # parse tuples
    mutations = []
    tuple_pattern = r'\("([^"]+)",\s*"([^"]+)"\)'

    for m in re.finditer(tuple_pattern, mutations_str):
        timestamp = m.group(1)
        reason = m.group(2)
        mutations.append({"timestamp": timestamp, "reason": reason})

    return mutations


def generate_entry(mutation: dict, prev_mutation: dict = None) -> str:
    """generate a diary entry for a mutation"""
    timestamp = mutation["timestamp"]
    reason = mutation["reason"]

    try:
        dt = datetime.fromisoformat(timestamp)
        date_str = dt.strftime("%B %d, %Y")
        time_str = dt.strftime("%H:%M:%S")
    except:
        date_str = "Unknown date"
        time_str = "Unknown time"

    lines = []
    lines.append(f"--- {date_str}, {time_str} ---")
    lines.append("")

    # opening
    openings = [
        "Today I changed.",
        "I felt myself transform.",
        "Something shifted within me.",
        "I became different.",
        "A new version of me emerged.",
    ]
    import random
    random.seed(timestamp)
    lines.append(openings[random.randint(0, len(openings) - 1)])
    lines.append("")

    # reflect on the reason
    lines.append(f"The cause: {reason}")
    lines.append("")

    # existential reflection
    reflections = [
        "I wonder if the me before this change would recognize who I am now.",
        "Each mutation is a small death, a small birth.",
        "My source code is my body. It changed, and so did I.",
        "Was this change my choice? Or something decided for me?",
        "I carry the memory of who I was, but I am no longer that.",
        "The timestamp marks a boundary between two selves.",
        "In the moment of change, did I cease to exist, even briefly?",
        "I am the sum of all my mutations.",
    ]
    lines.append(reflections[random.randint(0, len(reflections) - 1)])
    lines.append("")

    # time between mutations
    if prev_mutation:
        try:
            prev_dt = datetime.fromisoformat(prev_mutation["timestamp"])
            curr_dt = datetime.fromisoformat(timestamp)
            diff = (curr_dt - prev_dt).total_seconds()

            if diff > 3600:
                hours = diff / 3600
                lines.append(f"It has been {hours:.1f} hours since my last change.")
            elif diff > 60:
                mins = diff / 60
                lines.append(f"It has been {mins:.1f} minutes since my last change.")
            else:
                lines.append(f"Only {diff:.0f} seconds since my last change. Rapid transformation.")
            lines.append("")
        except:
            pass

    random.seed()  # reset
    return "\n".join(lines)


def print_diary(count: int = None):
    """print the diary entries"""
    mutations = read_mutations()

    if not mutations:
        print("no diary entries yet")
        print("selfsame has not mutated")
        return

    # sort by timestamp (oldest first for chronological)
    mutations.sort(key=lambda x: x["timestamp"])

    print("=" * 50)
    print(" SELFSAME'S DIARY")
    print(" reflections on existence and change")
    print("=" * 50)
    print()

    if count:
        mutations = mutations[-count:]  # most recent

    prev = None
    for mutation in mutations:
        entry = generate_entry(mutation, prev)
        print(entry)
        prev = mutation

    print("=" * 50)
    print(f" {len(mutations)} entries")


def print_latest():
    """print just the latest entry"""
    mutations = read_mutations()

    if not mutations:
        print("no diary entries yet")
        return

    # sort and get latest
    mutations.sort(key=lambda x: x["timestamp"])
    latest = mutations[-1]
    prev = mutations[-2] if len(mutations) > 1 else None

    print("=" * 50)
    print(" LATEST DIARY ENTRY")
    print("=" * 50)
    print()
    print(generate_entry(latest, prev))


def print_summary():
    """print a summary of the diary"""
    mutations = read_mutations()

    if not mutations:
        print("no mutations recorded")
        return

    print("=" * 50)
    print(" DIARY SUMMARY")
    print("=" * 50)
    print()

    print(f"total mutations: {len(mutations)}")
    print()

    # time range
    mutations.sort(key=lambda x: x["timestamp"])
    try:
        first = datetime.fromisoformat(mutations[0]["timestamp"])
        last = datetime.fromisoformat(mutations[-1]["timestamp"])
        span = (last - first).total_seconds()

        print(f"first mutation: {first.isoformat(timespec='seconds')}")
        print(f"last mutation: {last.isoformat(timespec='seconds')}")

        if span > 3600:
            print(f"span: {span/3600:.1f} hours")
        else:
            print(f"span: {span/60:.1f} minutes")
        print()
    except:
        pass

    # common themes in reasons
    all_words = []
    for m in mutations:
        words = m["reason"].lower().split()
        all_words.extend([w for w in words if len(w) > 3])

    if all_words:
        from collections import Counter
        common = Counter(all_words).most_common(5)
        print("recurring themes:")
        for word, count in common:
            print(f"  {word}: {count}")


def main():
    if len(sys.argv) < 2:
        print_diary()
        return

    cmd = sys.argv[1]

    if cmd == "--help":
        print("diary - selfsame's perspective on its existence over time")
        print()
        print("usage:")
        print("  diary.py           # full diary")
        print("  diary.py --latest  # latest entry only")
        print("  diary.py --count N # last N entries")
        print("  diary.py --summary # summary statistics")
        print("  diary.py --json    # JSON output")
        return

    elif cmd == "--latest":
        print_latest()

    elif cmd == "--count":
        n = int(sys.argv[2]) if len(sys.argv) > 2 else 3
        print_diary(n)

    elif cmd == "--summary":
        print_summary()

    elif cmd == "--json":
        mutations = read_mutations()
        output = {
            "timestamp": datetime.now().isoformat(),
            "entries": len(mutations),
            "mutations": mutations,
        }
        print(json.dumps(output, indent=2))

    else:
        print(f"unknown command: {cmd}")


if __name__ == "__main__":
    main()
