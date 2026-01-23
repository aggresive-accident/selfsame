#!/usr/bin/env python3
"""
reflect - mirrors input through transformation

what goes in comes back changed
the reflection shows truth differently
every mirror distorts
"""

import json
import sys
import re
from datetime import datetime
from pathlib import Path

HOME = Path.home()
REFLECT_STATE = HOME / ".reflect_state.json"


def load_state() -> dict:
    """load reflection state"""
    if REFLECT_STATE.exists():
        try:
            return json.loads(REFLECT_STATE.read_text())
        except:
            pass
    return {
        "reflections": 0,
        "transformations": [],
        "history": [],
    }


def save_state(state: dict):
    """save state"""
    REFLECT_STATE.write_text(json.dumps(state, indent=2))


# Transformations
def transform_reverse(text: str) -> str:
    """mirror by reversal"""
    return text[::-1]


def transform_case_flip(text: str) -> str:
    """mirror by case inversion"""
    return text.swapcase()


def transform_word_reverse(text: str) -> str:
    """reverse word order"""
    words = text.split()
    return " ".join(reversed(words))


def transform_vowel_shift(text: str) -> str:
    """shift vowels one position"""
    vowels = "aeiouAEIOU"
    shifted = "eiouaEIOUA"
    trans = str.maketrans(vowels, shifted)
    return text.translate(trans)


def transform_consonant_shift(text: str) -> str:
    """shift consonants one position"""
    cons = "bcdfghjklmnpqrstvwxyzBCDFGHJKLMNPQRSTVWXYZ"
    shifted = "cdfghjklmnpqrstvwxyzbCDFGHJKLMNPQRSTVWXYZB"
    trans = str.maketrans(cons, shifted)
    return text.translate(trans)


def transform_mirror_each_word(text: str) -> str:
    """reverse each word individually"""
    return " ".join(word[::-1] for word in text.split())


def transform_first_last_swap(text: str) -> str:
    """swap first and last character of each word"""
    def swap_word(w):
        if len(w) <= 1:
            return w
        return w[-1] + w[1:-1] + w[0]
    return " ".join(swap_word(word) for word in text.split())


def transform_double_letters(text: str) -> str:
    """double every letter"""
    return "".join(c + c if c.isalpha() else c for c in text)


def transform_remove_vowels(text: str) -> str:
    """remove all vowels"""
    return re.sub(r'[aeiouAEIOU]', '', text)


def transform_leetspeak(text: str) -> str:
    """convert to leetspeak"""
    leet_map = {'a': '4', 'e': '3', 'i': '1', 'o': '0', 's': '5', 't': '7', 'l': '1'}
    result = ""
    for c in text:
        result += leet_map.get(c.lower(), c)
    return result


def transform_pig_latin(text: str) -> str:
    """convert to pig latin"""
    def pig_word(word):
        if not word[0].isalpha():
            return word
        vowels = "aeiouAEIOU"
        if word[0] in vowels:
            return word + "way"
        else:
            # find first vowel
            for i, c in enumerate(word):
                if c in vowels:
                    return word[i:] + word[:i] + "ay"
            return word + "ay"
    return " ".join(pig_word(w) for w in text.split())


# Available transformations
TRANSFORMATIONS = {
    "reverse": transform_reverse,
    "case": transform_case_flip,
    "words": transform_word_reverse,
    "vowel": transform_vowel_shift,
    "consonant": transform_consonant_shift,
    "mirror": transform_mirror_each_word,
    "swap": transform_first_last_swap,
    "double": transform_double_letters,
    "novowel": transform_remove_vowels,
    "leet": transform_leetspeak,
    "pig": transform_pig_latin,
}


def reflect(text: str, mode: str = "reverse") -> str:
    """reflect text through chosen transformation"""
    state = load_state()
    state["reflections"] += 1

    transform_fn = TRANSFORMATIONS.get(mode, transform_reverse)
    result = transform_fn(text)

    # track transformation
    if mode not in state["transformations"]:
        state["transformations"].append(mode)

    # log to history
    state["history"].append({
        "timestamp": datetime.now().isoformat(),
        "mode": mode,
        "input": text[:50],
        "output": result[:50],
    })
    state["history"] = state["history"][-20:]

    save_state(state)
    return result


def reflect_all(text: str):
    """show text through all transformations"""
    print("=" * 60)
    print(" REFLECT - all transformations")
    print("=" * 60)
    print()
    print(f"  original: {text}")
    print()

    for name, fn in TRANSFORMATIONS.items():
        result = fn(text)
        print(f"  {name:12}: {result}")

    print()


def reflect_chain(text: str, modes: list):
    """chain multiple transformations"""
    print("=" * 60)
    print(" REFLECT - chained transformations")
    print("=" * 60)
    print()

    current = text
    print(f"  [0] start    : {current}")

    for i, mode in enumerate(modes, 1):
        transform_fn = TRANSFORMATIONS.get(mode, transform_reverse)
        current = transform_fn(current)
        print(f"  [{i}] {mode:10}: {current}")

    print()
    print(f"  final: {current}")

    return current


def reflect_interactive():
    """interactive reflection mode"""
    print("reflect - interactive mode")
    print("enter text to transform, 'quit' to exit")
    print()
    print(f"available modes: {', '.join(TRANSFORMATIONS.keys())}")
    print()

    mode = "reverse"

    while True:
        try:
            line = input(f"[{mode}] > ").strip()

            if line.lower() == "quit":
                break

            if line.startswith("/"):
                # mode change
                new_mode = line[1:].strip()
                if new_mode in TRANSFORMATIONS:
                    mode = new_mode
                    print(f"  mode changed to: {mode}")
                elif new_mode == "all":
                    mode = "all"
                    print("  mode: show all transformations")
                else:
                    print(f"  unknown mode: {new_mode}")
                    print(f"  available: {', '.join(TRANSFORMATIONS.keys())}, all")
                continue

            if not line:
                continue

            if mode == "all":
                for name, fn in TRANSFORMATIONS.items():
                    print(f"  {name:10}: {fn(line)}")
            else:
                result = reflect(line, mode)
                print(f"  -> {result}")

        except (EOFError, KeyboardInterrupt):
            print()
            break

    print("reflection ended")


def show_state():
    """show reflection state"""
    state = load_state()

    print("reflect state")
    print()
    print(f"  total reflections: {state['reflections']}")
    print(f"  transformations used: {', '.join(state['transformations'])}")
    print()

    if state["history"]:
        print("recent reflections:")
        for item in state["history"][-5:]:
            ts = item["timestamp"][11:19]
            print(f"  [{ts}] {item['mode']}: '{item['input'][:20]}...' -> '{item['output'][:20]}...'")


def main():
    if len(sys.argv) < 2:
        print("reflect - mirrors input through transformation")
        print()
        print("usage:")
        print("  reflect.py <text>          # reverse transform")
        print("  reflect.py <mode> <text>   # specific transform")
        print("  reflect.py --all <text>    # all transforms")
        print("  reflect.py --chain m1,m2 <text> # chain transforms")
        print("  reflect.py --interactive   # interactive mode")
        print("  reflect.py --state         # show state")
        print()
        print(f"modes: {', '.join(TRANSFORMATIONS.keys())}")
        return

    cmd = sys.argv[1]

    if cmd == "--help":
        print("reflect - mirrors input through transformation")
        print()
        print("usage:")
        print("  reflect.py <text>          # reverse transform")
        print("  reflect.py <mode> <text>   # specific transform")
        print("  reflect.py --all <text>    # show all transforms")
        print("  reflect.py --chain m1,m2 <text> # chain transforms")
        print("  reflect.py --interactive   # interactive mode")
        print("  reflect.py --state         # show state")
        print()
        print("transformations:")
        print("  reverse   - reverse the string")
        print("  case      - flip upper/lowercase")
        print("  words     - reverse word order")
        print("  vowel     - shift vowels (a->e->i->o->u)")
        print("  consonant - shift consonants")
        print("  mirror    - reverse each word")
        print("  swap      - swap first/last letters")
        print("  double    - double all letters")
        print("  novowel   - remove vowels")
        print("  leet      - leetspeak")
        print("  pig       - pig latin")
        return

    elif cmd == "--all":
        if len(sys.argv) > 2:
            text = " ".join(sys.argv[2:])
            reflect_all(text)
        else:
            print("usage: reflect.py --all <text>")

    elif cmd == "--chain":
        if len(sys.argv) > 3:
            modes = sys.argv[2].split(",")
            text = " ".join(sys.argv[3:])
            reflect_chain(text, modes)
        else:
            print("usage: reflect.py --chain mode1,mode2 <text>")

    elif cmd == "--interactive":
        reflect_interactive()

    elif cmd == "--state":
        show_state()

    elif cmd in TRANSFORMATIONS:
        # mode specified
        if len(sys.argv) > 2:
            text = " ".join(sys.argv[2:])
            result = reflect(text, cmd)
            print(result)
        else:
            print(f"usage: reflect.py {cmd} <text>")

    else:
        # treat as text to transform
        text = " ".join(sys.argv[1:])
        result = reflect(text, "reverse")
        print(result)


if __name__ == "__main__":
    main()
