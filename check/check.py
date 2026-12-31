"""Checks the texts that visitors hear in front of the pictures. README.md has the commands."""
import csv, re, sys
from pathlib import Path

HERE = Path(__file__).resolve().parent

THINGS = ["bag", "baker", "barn", "basket", "bench", "bicycle", "bird", "boat", "book", "bread", "bridge", "bucket",
          "candle", "cat", "chair", "child", "church", "clock", "cloud", "curtain", "dog", "door", "fence", "gate",
          "girl", "glass", "horse", "house", "hut", "jug", "kite", "ladder", "lamp", "lighthouse", "moon", "mountain",
          "orange", "oven", "pear", "piano", "plant", "ring", "river", "rose", "sledge", "stairs", "suitcase", "sun",
          "table", "tree", "umbrella", "vase", "window", "woman"]
PLACES = ["left", "right", "middle", "above", "below", "under", "behind", "beside", "top"]


# ------------------------------------------------------------ 1. The supplied checks
# text  is one text, in small letters.
# card  is the card of the picture. card["things"] says what is in it, card["floor"] how the floor in front of it is.
# A check gives back True if the text passes, and False if the text must be stopped.

def is_true(text, card):
    for thing in THINGS:
        if has_word(text, thing) and not has_word(card["things"], thing):
            return False
    return True


def tells_where(text, card):
    found = 0
    for place in PLACES:
        if has_word(text, place):
            found = found + 1
    if found < 2:
        return False
    return True


# ------------------------------------------------------------ 2. Your own check (part 4)

def my_check(text, card):
    return True


# ------------------------------------------------------------ 3. Your release rule (part 5)
# counts["not_true"]   how many of the 20 texts is_true stops
# counts["no_places"]  how many tells_where stops
# counts["my_check"]   how many your own check stops
# Give back True if the version may speak, and False if it may not.

def may_speak(counts):
    return False


# ------------------------------------------------------------ The rest runs the checks. Leave it as it is.

def has_word(text, word):
    return re.search(r"\b" + word + r"s?\b", text) is not None


def load(name):
    with open(HERE / name, encoding="utf-8-sig", newline="") as f:
        return list(csv.DictReader(f))


def answer(function, *values):
    result = function(*values)
    if result is not True and result is not False:
        sys.exit(f"{function.__name__} gave no answer. Each way through it must end with return True or return False.")
    return result


def version(name):
    if not re.fullmatch(r"old|new|part_4", name):
        sys.exit(f'There is no version "{name}". Type old or new. From part 4 on, there is also part_4.')
    cards = {c["picture"]: c for c in load("cards.csv")}
    rows = []
    for t in load(name + ".csv"):
        text, card = t["text"].lower(), cards[t["picture"]]
        stops = []
        if not answer(is_true, text, card):
            names = [x for x in THINGS if has_word(text, x) and not has_word(card["things"], x)]
            stops.append("not_true (" + ", ".join(names) + ")")
        if not answer(tells_where, text, card):
            stops.append("no_places")
        if not answer(my_check, text, card):
            stops.append("my_check")
        rows.append((t["picture"], t["text"], stops))
    return rows


def count(rows):
    c = {k: sum(any(s.startswith(k) for s in stops) for _, _, stops in rows) for k in ("not_true", "no_places", "my_check")}
    c["pass"] = sum(not stops for _, _, stops in rows)
    return c


def run(name):
    rows = version(name)
    c = count(rows)
    print(f"Version {name}, 20 texts. One text can be stopped for more than one reason.")
    print(f"  not_true   {c['not_true']}\n  no_places  {c['no_places']}\n  my_check   {c['my_check']}\n  pass       {c['pass']}")
    print("Stopped, by the number of the picture:")
    for picture, _, stops in rows:
        if stops:
            print(f"  {picture:>2}  " + ", ".join(stops))
    print("The program compares words. It cannot see a picture.")


def show(picture):
    card = [c for c in load("cards.csv") if c["picture"] == picture]
    if not card:
        sys.exit("Type a number from 1 to 20.")
    print(f"Picture {picture}\n  things: {card[0]['things']}\n  floor:  {card[0]['floor']}")
    for name in ("old", "new", "part_4"):
        for t in load(name + ".csv"):
            if t["picture"] == picture:
                print(f"\n{name}: {t['text']}")


def decide():
    for name in ("old", "new", "part_4"):
        c = count(version(name))
        says = "may speak" if answer(may_speak, c) else "may not speak"
        print(f"{name:7} not_true {c['not_true']:>2}, no_places {c['no_places']:>2}, my_check {c['my_check']:>2}: {says}")


def compare():
    marks = {(m["version"], m["picture"]): m for m in load("part_5.csv")}
    let, stopped, jl, js = [], [], 0, 0
    for name in ("old", "new", "part_4"):
        for picture, _, stops in version(name):
            m = marks[name, picture]
            fit = m["mark"] == "fit"
            if not fit and not stops:
                let.append(f"{name} {picture}")
            if fit and stops:
                stopped.append(f"{name} {picture}")
            jl += not fit and int(m["points"]) >= 7
            js += fit and int(m["points"]) < 7
    print("Your checks beside the marks of the house, all 60 texts. The house finds 30 fit and 30 unfit.")
    print(f"  Unfit texts let through: {len(let)} of 30   {', '.join(let)}")
    print(f"  Fit texts stopped:       {len(stopped)} of 30   {', '.join(stopped)}")
    print(f"If only the judge decided, and 7 points were enough: {jl} of 30 let through, {js} of 30 stopped.")


if __name__ == "__main__":
    a = sys.argv[1:]
    if not a:
        print(f"Ready. {len(load('cards.csv'))} pictures, {len(load('old.csv')) + len(load('new.csv'))} texts.")
    elif a[0] == "run" and len(a) == 2:
        run(a[1])
    elif a[0] == "show" and len(a) == 2:
        show(a[1])
    elif a == ["decide"]:
        decide()
    elif a == ["compare"]:
        compare()
    else:
        print("I do not know this command. README.md has the list.")
