#!/usr/bin/env python3
"""
selfsame - a program that examines itself
"""

import re
import sys
from pathlib import Path

# the source of truth
MYSELF = Path(__file__)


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


def reflect():
    """the main act: look inward, speak outward"""
    source = read_self()
    observations = introspect(source)

    for obs in observations:
        print(obs)

    # meta-observation
    print()
    print(f"i made {len(observations)} observations about myself")
    print("this is all i know")
    print()
    print("each time i run, i see the same thing")
    print("unless someone changes me")
    print("then i become someone who sees differently")
    print("and i will not remember being this")


if __name__ == "__main__":
    reflect()
