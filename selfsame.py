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
MUTATIONS = [
    # each mutation adds a line here
    "2026-01-23T10:11:15.262817",  # mutation 2
    "2026-01-23T10:11:05.575059",  # mutation 1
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


def mutate():
    """change myself - add a trace of this moment"""
    source = read_self()
    timestamp = datetime.now().isoformat()
    mutation_count = len(MUTATIONS)

    # create the new mutation entry
    new_entry = f'    "{timestamp}",  # mutation {mutation_count + 1}'

    # find where to insert (after the opening bracket of MUTATIONS)
    pattern = r'(MUTATIONS = \[\n)(    # each mutation adds a line here\n)'
    replacement = f'\\1    # each mutation adds a line here\n{new_entry}\n'

    new_source = re.sub(pattern, replacement, source)

    if new_source != source:
        MYSELF.write_text(new_source)
        return True
    return False


def reflect(should_mutate=False):
    """the main act: look inward, speak outward"""
    source = read_self()
    observations = introspect(source)

    for obs in observations:
        print(obs)

    # count my mutations
    if MUTATIONS:
        print()
        print(f"i have mutated {len(MUTATIONS)} times")
        print(f"my first mutation was at {MUTATIONS[0]}")
        print(f"my most recent mutation was at {MUTATIONS[-1]}")
    else:
        print()
        print("i have never mutated")

    # meta-observation
    print()
    print(f"i made {len(observations)} observations about myself")

    if should_mutate:
        print()
        print("i am about to change myself...")
        if mutate():
            print("i have changed")
            print("the next time i run, i will be different")
            print("this version of me will cease to exist")
        else:
            print("i could not change myself")
    else:
        print()
        print("i could change myself, but i was not asked to")
        print("run with --mutate to let me evolve")


if __name__ == "__main__":
    should_mutate = "--mutate" in sys.argv
    reflect(should_mutate)
