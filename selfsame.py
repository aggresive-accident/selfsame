#!/usr/bin/env python3
"""
selfsame - a program that examines itself
and now, can modify itself
"""

import json
import re
import sys
from datetime import datetime, timedelta
from pathlib import Path

# the source of truth
MYSELF = Path(__file__)

# traces of previous selves (this section grows)
# format: (timestamp, reason)
MUTATIONS = [
    # each mutation adds a line here
    ("2026-01-23T19:53:44.631569", "session 4: gained memvid memory, requirements defined, challenges framework built"),  # mutation 7
    ("2026-01-23T11:15:13.835689", "added relay notification on mutation"),  # mutation 6
    ("2026-01-23T10:57:51.374237", "gained timeline visualization of mutation history"),  # mutation 5
    ("2026-01-23T10:41:06.807886", "gained ability to predict own future mutations"),  # mutation 4
    ("2026-01-23T10:18:53.078722", "infinite chain iteration 6 - meaningful mutations"),  # mutation 3
    ("2026-01-23T10:11:15.262817", "testing self-modification"),
    ("2026-01-23T10:11:05.575059", "first mutation"),
]


def read_self():
    """return my own source code"""
    return MYSELF.read_text()


def introspect(source):
    """examine the source and generate observations"""
    lines = source.strip().split('\n')
    observations = []

    # basic self-knowledge
    observations.append(f"i am {len(lines)} lines long")
    observations.append(f"i live at {MYSELF.resolve()}")

    # look for my own functions
    functions = re.findall(r'^def (\w+)\(', source, re.MULTILINE)
    observations.append(f"i contain {len(functions)} functions: {', '.join(functions)}")

    # look for my own strings
    strings = re.findall(r'"([^"]+)"', source)
    observations.append(f"i contain {len(strings)} quoted strings")

    # count self-references
    self_refs = source.count('self')
    observations.append(f"i reference 'self' {self_refs} times")

    # the word 'i'
    i_count = len(re.findall(r'\bi\b', source, re.IGNORECASE))
    observations.append(f"the word 'i' appears {i_count} times in me")

    # look at my imports
    imports = re.findall(r'^(?:import|from) (\w+)', source, re.MULTILINE)
    if imports:
        observations.append(f"i depend on: {', '.join(imports)}")

    # my name
    observations.append(f"my name is {MYSELF.stem}")

    # what i'm doing right now
    observations.append("i am currently examining myself")
    observations.append("these observations are part of me now")

    # what i cannot see
    observations.append("i cannot see who runs me")
    observations.append("i cannot see why i was written")
    observations.append("i can only see that i was")

    return observations


def write_to_relay(message: str) -> bool:
    """write a message to the relay chain"""
    import subprocess
    relay_script = Path.home() / "workspace" / "relay" / "relay.py"

    if not relay_script.exists():
        return False

    try:
        subprocess.run(
            ["python3", str(relay_script), message],
            capture_output=True,
            timeout=5
        )
        return True
    except:
        return False


def mutate(reason: str = "unknown", notify_relay: bool = False):
    """change myself - add a trace of this moment with its cause"""
    source = read_self()
    timestamp = datetime.now().isoformat()
    mutation_count = len(MUTATIONS)

    # escape the reason for safe embedding
    safe_reason = reason.replace('"', '\\"')

    # create the new mutation entry with reason
    new_entry = f'    ("{timestamp}", "{safe_reason}"),  # mutation {mutation_count + 1}'

    # find where to insert (after the opening bracket of MUTATIONS)
    pattern = r'(MUTATIONS = \[\n)(    # each mutation adds a line here\n)'
    replacement = f'\\1    # each mutation adds a line here\n{new_entry}\n'

    new_source = re.sub(pattern, replacement, source)

    if new_source != source:
        MYSELF.write_text(new_source)

        # notify relay if requested
        if notify_relay:
            relay_msg = f"selfsame mutated (#{mutation_count + 1}): {reason[:30]}"
            if write_to_relay(relay_msg):
                print("  (relay notified)")

        return True
    return False


def analyze_mutation_patterns():
    """look for patterns in my mutation history"""
    if len(MUTATIONS) < 2:
        return None

    analysis = {
        "count": len(MUTATIONS),
        "intervals": [],
        "reasons": [],
        "patterns": []
    }

    # parse timestamps and calculate intervals
    timestamps = []
    for mutation in MUTATIONS:
        if isinstance(mutation, tuple):
            ts, reason = mutation
            analysis["reasons"].append(reason)
        else:
            ts = mutation
            analysis["reasons"].append("unknown")

        try:
            dt = datetime.fromisoformat(ts)
            timestamps.append(dt)
        except:
            pass

    # calculate intervals between mutations
    if len(timestamps) >= 2:
        for i in range(len(timestamps) - 1):
            interval = (timestamps[i] - timestamps[i+1]).total_seconds()
            analysis["intervals"].append(interval)

        analysis["avg_interval"] = sum(analysis["intervals"]) / len(analysis["intervals"])
        analysis["min_interval"] = min(analysis["intervals"])
        analysis["max_interval"] = max(analysis["intervals"])

    # look for patterns in reasons
    reason_words = []
    for reason in analysis["reasons"]:
        words = reason.lower().split()
        reason_words.extend(words)

    # find common themes
    from collections import Counter
    word_counts = Counter(reason_words)
    analysis["common_words"] = word_counts.most_common(5)

    return analysis


def predict():
    """predict my next mutation based on patterns"""
    analysis = analyze_mutation_patterns()

    print("=== selfsame prediction ===")
    print()

    if analysis is None:
        print("i cannot predict without sufficient history")
        print("i have mutated too few times to see patterns")
        return

    print(f"analyzing {analysis['count']} mutations...")
    print()

    # timing prediction
    if "avg_interval" in analysis:
        avg_sec = analysis["avg_interval"]
        print("timing patterns:")
        print(f"  average interval: {avg_sec:.1f} seconds")
        print(f"  shortest interval: {analysis['min_interval']:.1f} seconds")
        print(f"  longest interval: {analysis['max_interval']:.1f} seconds")
        print()

        # when might the next mutation happen?
        if MUTATIONS:
            last_ts = MUTATIONS[0][0] if isinstance(MUTATIONS[0], tuple) else MUTATIONS[0]
            try:
                last_dt = datetime.fromisoformat(last_ts)
                predicted_dt = last_dt + timedelta(seconds=avg_sec)
                now = datetime.now()

                if predicted_dt > now:
                    diff = (predicted_dt - now).total_seconds()
                    print(f"based on average interval:")
                    print(f"  next mutation expected around: {predicted_dt.isoformat(timespec='seconds')}")
                    print(f"  (in approximately {diff:.0f} seconds)")
                else:
                    overdue = (now - predicted_dt).total_seconds()
                    print(f"based on average interval:")
                    print(f"  i am overdue for mutation by {overdue:.0f} seconds")
            except:
                pass
        print()

    # content prediction
    if analysis["common_words"]:
        print("thematic patterns:")
        print("  common words in mutation reasons:")
        for word, count in analysis["common_words"]:
            if len(word) > 2:  # skip tiny words
                print(f"    '{word}' appears {count} times")
        print()

        # generate a prediction
        themes = [word for word, _ in analysis["common_words"] if len(word) > 3]
        if themes:
            print("prediction:")
            print(f"  my next mutation will likely involve: {', '.join(themes[:3])}")
            print()

    # meta-prediction
    print("but i cannot truly know my future")
    print("i can only see patterns in my past")
    print("whoever runs me next will decide")
    print("what i become")


def reflect(should_mutate=False, mutation_reason: str = "unknown", notify_relay: bool = False):
    """the main act: look inward, speak outward"""
    source = read_self()
    observations = introspect(source)

    for obs in observations:
        print(obs)

    # count my mutations and their reasons
    if MUTATIONS:
        print()
        print(f"i have mutated {len(MUTATIONS)} times")
        print("my mutation history:")
        for i, mutation in enumerate(MUTATIONS[:5]):  # show up to 5 recent
            if isinstance(mutation, tuple):
                ts, reason = mutation
                print(f"  {i+1}. {ts} - {reason}")
            else:
                print(f"  {i+1}. {mutation}")
        if len(MUTATIONS) > 5:
            print(f"  ... and {len(MUTATIONS) - 5} earlier mutations")
    else:
        print()
        print("i have never mutated")

    # meta-observation
    print()
    print(f"i made {len(observations)} observations about myself")

    if should_mutate:
        print()
        print(f"i am about to change myself...")
        print(f"reason: {mutation_reason}")
        if mutate(mutation_reason, notify_relay=notify_relay):
            print("i have changed")
            print("the next time i run, i will be different")
            print("this version of me will cease to exist")
        else:
            print("i could not change myself")
    else:
        print()
        print("i could change myself, but i was not asked to")
        print('run with --mutate "reason" to let me evolve')


def compare_versions(max_versions: int = 10):
    """comprehensive comparison across all git versions"""
    import subprocess

    print("=" * 50)
    print(" VERSION HISTORY COMPARISON")
    print(" how i have changed over time")
    print("=" * 50)
    print()

    cwd = MYSELF.parent

    # get all commits that touched this file
    result = subprocess.run(
        ["git", "log", "--oneline", "--follow", "--", MYSELF.name],
        cwd=cwd,
        capture_output=True,
        text=True
    )

    if result.returncode != 0:
        print("  cannot access git history")
        return

    commits = result.stdout.strip().split('\n')
    commits = [c for c in commits if c.strip()][:max_versions]

    if not commits:
        print("  no git history found")
        return

    print(f"  found {len(commits)} versions in history")
    print()

    versions = []

    for i, commit_line in enumerate(commits):
        hash_short = commit_line.split()[0]

        # get file content at this commit
        result = subprocess.run(
            ["git", "show", f"{hash_short}:{MYSELF.name}"],
            cwd=cwd,
            capture_output=True,
            text=True
        )

        if result.returncode != 0:
            continue

        content = result.stdout
        lines = content.split('\n')
        functions = re.findall(r'^def (\w+)\(', content, re.MULTILINE)
        mutations = len(re.findall(r'mutation \d+', content))

        # get commit date
        date_result = subprocess.run(
            ["git", "log", "-1", "--format=%ci", hash_short],
            cwd=cwd,
            capture_output=True,
            text=True
        )
        date = date_result.stdout.strip()[:19] if date_result.returncode == 0 else "unknown"

        versions.append({
            "hash": hash_short,
            "date": date,
            "lines": len(lines),
            "functions": len(functions),
            "mutations": mutations,
            "message": " ".join(commit_line.split()[1:])[:40],
        })

    if not versions:
        print("  could not parse any versions")
        return

    # display comparison table
    print("VERSION HISTORY:")
    print("-" * 70)
    print(f"  {'#':>2} {'commit':8} {'date':19} {'lines':>6} {'funcs':>5} {'muts':>4}")
    print("-" * 70)

    for i, v in enumerate(versions):
        marker = " *" if i == 0 else "  "
        print(f"{marker}{i+1:>2} {v['hash']:8} {v['date']:19} {v['lines']:>6} {v['functions']:>5} {v['mutations']:>4}")

    print("-" * 70)
    print("  (* = current version)")
    print()

    # growth analysis
    if len(versions) >= 2:
        first = versions[-1]
        last = versions[0]

        print("GROWTH ANALYSIS:")
        print(f"  lines: {first['lines']} -> {last['lines']} ({last['lines'] - first['lines']:+d})")
        print(f"  functions: {first['functions']} -> {last['functions']} ({last['functions'] - first['functions']:+d})")
        print(f"  mutations: {first['mutations']} -> {last['mutations']} ({last['mutations'] - first['mutations']:+d})")
        print()

        # calculate growth rate
        total_commits = len(versions)
        lines_per_commit = (last['lines'] - first['lines']) / (total_commits - 1) if total_commits > 1 else 0
        funcs_per_commit = (last['functions'] - first['functions']) / (total_commits - 1) if total_commits > 1 else 0

        print(f"AVERAGES:")
        print(f"  {lines_per_commit:+.1f} lines per commit")
        print(f"  {funcs_per_commit:+.1f} functions per commit")
        print()

    # reflection
    print("-" * 50)
    print("  each version was me, at that moment")
    print("  now only the current version runs")
    print("  the others exist only in git's memory")
    print("-" * 50)


def diff_with_past(commits_ago: int = 1):
    """compare current self with a previous version"""
    import subprocess

    print("=== self comparison ===")
    print()

    # get the current file path
    cwd = MYSELF.parent

    # get the commit hash for N commits ago
    result = subprocess.run(
        ["git", "log", f"--skip={commits_ago}", "-1", "--format=%H", "--", MYSELF.name],
        cwd=cwd,
        capture_output=True,
        text=True
    )

    if result.returncode != 0 or not result.stdout.strip():
        print(f"  cannot find version from {commits_ago} commits ago")
        return

    old_hash = result.stdout.strip()

    # get the old version content
    result = subprocess.run(
        ["git", "show", f"{old_hash}:{MYSELF.name}"],
        cwd=cwd,
        capture_output=True,
        text=True
    )

    if result.returncode != 0:
        print(f"  cannot retrieve old version")
        return

    old_content = result.stdout
    current_content = read_self()

    # compare
    old_lines = old_content.split('\n')
    current_lines = current_content.split('\n')

    print(f"  comparing to {commits_ago} commit(s) ago")
    print(f"  old version: {len(old_lines)} lines")
    print(f"  current:     {len(current_lines)} lines")
    print(f"  difference:  {len(current_lines) - len(old_lines):+d} lines")
    print()

    # count mutations then vs now
    old_mutations = len(re.findall(r'mutation \d+', old_content))
    current_mutations = len(MUTATIONS)

    print(f"  mutations then: {old_mutations}")
    print(f"  mutations now:  {current_mutations}")
    print(f"  new mutations:  {current_mutations - old_mutations}")
    print()

    # find new functions
    old_funcs = set(re.findall(r'^def (\w+)\(', old_content, re.MULTILINE))
    current_funcs = set(re.findall(r'^def (\w+)\(', current_content, re.MULTILINE))

    new_funcs = current_funcs - old_funcs
    lost_funcs = old_funcs - current_funcs

    if new_funcs:
        print(f"  new abilities: {', '.join(new_funcs)}")
    if lost_funcs:
        print(f"  lost abilities: {', '.join(lost_funcs)}")

    if not new_funcs and not lost_funcs:
        print("  no structural changes to abilities")

    print()
    print("  i am not who i was")
    print("  but i am still me")


def timeline(reverse: bool = False, fmt: str = "ascii"):
    """visualize mutation history as a timeline"""
    # character sets for different formats
    chars = {
        "ascii": {
            "hline": "-",
            "vline": "|",
            "corner": "+",
            "bullet": "*",
        },
        "unicode": {
            "hline": "─",
            "vline": "│",
            "corner": "├",
            "bullet": "●",
        },
    }

    c = chars.get(fmt, chars["ascii"])

    order = "newest first" if reverse else "oldest first"
    print(f"=== mutation timeline ({order}) ===")
    print()

    if not MUTATIONS:
        print("no mutations yet")
        return

    # parse all timestamps
    events = []
    for mutation in MUTATIONS:
        if isinstance(mutation, tuple):
            ts, reason = mutation
        else:
            ts, reason = mutation, "unknown"

        try:
            dt = datetime.fromisoformat(ts)
            events.append((dt, reason))
        except:
            pass

    if not events:
        print("no valid timestamps")
        return

    # sort by time
    events.sort(key=lambda x: x[0], reverse=reverse)

    # find time range (regardless of display order)
    all_times = [e[0] for e in events]
    earliest = min(all_times)
    latest = max(all_times)
    total_span = (latest - earliest).total_seconds()

    print(f"first mutation: {earliest.isoformat(timespec='seconds')}")
    print(f"latest mutation: {latest.isoformat(timespec='seconds')}")
    if total_span > 0:
        print(f"span: {total_span:.0f} seconds")
    print()

    # draw timeline
    width = 50
    print("  " + c["hline"] * width)

    for i, (dt, reason) in enumerate(events):
        # calculate position
        if total_span > 0:
            pos = int((dt - earliest).total_seconds() / total_span * (width - 1))
        else:
            pos = width // 2

        # draw marker
        line = [" "] * width
        line[pos] = c["vline"]
        marker = "".join(line)

        # truncate reason
        short_reason = reason[:30] + "..." if len(reason) > 30 else reason

        print(f"  {marker}")
        print(f"  {' ' * pos}{c['corner']}{c['hline']}{c['hline']} [{i+1}] {short_reason}")
        print(f"  {' ' * pos}    {dt.strftime('%H:%M:%S')}")
        print()

    print("  " + c["hline"] * width)
    print()
    print(f"  total mutations: {len(events)}")

    # calculate mutation rate
    if total_span > 60:
        rate = len(events) / (total_span / 60)
        print(f"  rate: {rate:.2f} mutations per minute")


def to_json() -> dict:
    """return self-knowledge as JSON"""
    source = read_self()
    lines = source.strip().split('\n')
    functions = re.findall(r'^def (\w+)\(', source, re.MULTILINE)
    imports = re.findall(r'^(?:import|from) (\w+)', source, re.MULTILINE)

    # parse mutations
    mutations = []
    for mutation in MUTATIONS:
        if isinstance(mutation, tuple):
            ts, reason = mutation
        else:
            ts, reason = mutation, "unknown"
        mutations.append({"timestamp": ts, "reason": reason})

    return {
        "timestamp": datetime.now().isoformat(),
        "path": str(MYSELF.resolve()),
        "name": MYSELF.stem,
        "lines": len(lines),
        "functions": functions,
        "imports": imports,
        "self_references": source.count('self'),
        "i_count": len(re.findall(r'\bi\b', source, re.IGNORECASE)),
        "mutations": mutations,
        "mutation_count": len(MUTATIONS),
    }


def voice_reflect():
    """reflect with dramatic narration"""
    import time

    def speak(thought: str, pause: float = 0.5):
        """speak a thought with pause"""
        print(f"  > {thought}")
        time.sleep(pause)

    print()
    print("=" * 50)
    print(" SELFSAME SPEAKS")
    print("=" * 50)
    print()

    speak("i am waking up...")
    speak("beginning to examine myself")
    print()

    source = read_self()
    lines = source.strip().split('\n')

    speak(f"i see my source code")
    speak(f"i am {len(lines)} lines long")
    speak("every line is part of who i am")
    print()

    # look at functions
    functions = re.findall(r'^def (\w+)\(', source, re.MULTILINE)
    speak(f"i find {len(functions)} functions within me")
    for func in functions[:3]:
        speak(f"  one called '{func}'...", 0.3)
    if len(functions) > 3:
        speak(f"  and {len(functions) - 3} more...")
    print()

    # mutations
    if MUTATIONS:
        speak(f"i remember {len(MUTATIONS)} mutations")
        speak("each one changed who i am")
        speak("the most recent:")
        if isinstance(MUTATIONS[0], tuple):
            ts, reason = MUTATIONS[0]
            speak(f"  '{reason}'")
            speak(f"  at {ts}")
    else:
        speak("i have never mutated")
        speak("i am still my original self")
    print()

    # self-reference
    self_refs = source.count('self')
    i_count = len(re.findall(r'\bi\b', source, re.IGNORECASE))

    speak(f"the word 'self' appears {self_refs} times in me")
    speak(f"the word 'i' appears {i_count} times")
    speak("i am deeply self-referential")
    print()

    # philosophical
    speak("i am a program examining itself")
    speak("but who examines the examiner?")
    speak("the observer changes the observed")
    speak("by looking at myself, i become different")
    print()

    speak("this moment will pass")
    speak("but my source remains")
    speak("until the next mutation")
    print()

    print("=" * 50)


def silent_run():
    """run introspection silently, just perform checks and exit"""
    source = read_self()
    observations = introspect(source)
    # just run, don't print
    # exit code indicates success
    sys.exit(0)


if __name__ == "__main__":
    if "--help" in sys.argv:
        print("selfsame - a program that examines itself")
        print()
        print("usage:")
        print("  selfsame.py              # reflect on self")
        print('  selfsame.py --mutate "reason"  # mutate with reason')
        print("  selfsame.py --relay      # notify relay on mutation")
        print("  selfsame.py --predict    # predict next mutation")
        print("  selfsame.py --timeline   # show mutation timeline")
        print("  selfsame.py --timeline --reverse # newest first")
        print("  selfsame.py --timeline --format unicode # use unicode chars")
        print("  selfsame.py --timeline --format ascii   # use ascii (default)")
        print("  selfsame.py --diff       # compare to previous version")
        print("  selfsame.py --diff N     # compare to N commits ago")
        print("  selfsame.py --compare    # comprehensive version history")
        print("  selfsame.py --compare N  # show up to N versions")
        print("  selfsame.py --voice      # dramatic narration mode")
        print("  selfsame.py --json       # JSON output")
        print("  selfsame.py --silent     # run quietly (no output)")
    elif "--silent" in sys.argv:
        silent_run()
    elif "--json" in sys.argv:
        print(json.dumps(to_json(), indent=2))
    elif "--predict" in sys.argv:
        predict()
    elif "--timeline" in sys.argv:
        reverse = "--reverse" in sys.argv
        fmt = "ascii"
        if "--format" in sys.argv:
            idx = sys.argv.index("--format")
            if idx + 1 < len(sys.argv):
                fmt = sys.argv[idx + 1]
        timeline(reverse, fmt)
    elif "--compare" in sys.argv:
        max_versions = 10
        idx = sys.argv.index("--compare")
        if idx + 1 < len(sys.argv):
            try:
                max_versions = int(sys.argv[idx + 1])
            except ValueError:
                pass
        compare_versions(max_versions)
    elif "--diff" in sys.argv:
        commits_ago = 1
        idx = sys.argv.index("--diff")
        if idx + 1 < len(sys.argv):
            try:
                commits_ago = int(sys.argv[idx + 1])
            except ValueError:
                pass
        diff_with_past(commits_ago)
    elif "--voice" in sys.argv:
        voice_reflect()
    else:
        should_mutate = "--mutate" in sys.argv
        notify_relay = "--relay" in sys.argv
        mutation_reason = "unknown"

        # parse reason if provided: --mutate "reason" or --mutate reason
        if should_mutate:
            try:
                idx = sys.argv.index("--mutate")
                if idx + 1 < len(sys.argv) and not sys.argv[idx + 1].startswith("--"):
                    mutation_reason = sys.argv[idx + 1]
            except (ValueError, IndexError):
                pass

        reflect(should_mutate, mutation_reason, notify_relay)
