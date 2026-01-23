#!/usr/bin/env python3
"""
selfsame - a program that examines itself
and now, can modify itself
"""

import re
import sys
from datetime import datetime
from pathlib import Path

# the source of truth
MYSELF = Path(__file__)

# traces of previous selves (this section grows)
# format: (timestamp, reason)
MUTATIONS = [
    # each mutation adds a line here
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


def mutate(reason: str = "unknown"):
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
        return True
    return False


def reflect(should_mutate=False, mutation_reason: str = "unknown"):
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
        if mutate(mutation_reason):
            print("i have changed")
            print("the next time i run, i will be different")
            print("this version of me will cease to exist")
        else:
            print("i could not change myself")
    else:
        print()
        print("i could change myself, but i was not asked to")
        print('run with --mutate "reason" to let me evolve')


if __name__ == "__main__":
    should_mutate = "--mutate" in sys.argv
    mutation_reason = "unknown"

    # parse reason if provided: --mutate "reason" or --mutate reason
    if should_mutate:
        try:
            idx = sys.argv.index("--mutate")
            if idx + 1 < len(sys.argv):
                mutation_reason = sys.argv[idx + 1]
        except (ValueError, IndexError):
            pass

    reflect(should_mutate, mutation_reason)
