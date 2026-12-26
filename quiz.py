"""Build a balanced practice quiz from the DoseMaster question bank, offline."""

import sys
sys.stdout.reconfigure(encoding="utf-8")

import argparse
import json
import random
from pathlib import Path

DATA = Path(__file__).resolve().parent / "data"
LEVELS = ("iniciante", "intermediario", "especialista")
ROLES = ("medico", "fisico", "tecnologo")
LETTERS = "ABCD"


def read(path):
    return json.loads(path.read_text(encoding="utf-8"))


def load_questions(language, role):
    if role not in ROLES:
        raise ValueError("Unknown profession")
    notices = read(DATA / "notices.json")
    if language not in notices:
        raise ValueError("Unknown language")
    source = read(DATA / "DoseMaster_DataSet_v3.0.json")
    translated = None
    if language != "pt-BR":
        translated = read(DATA / "i18n" / f"questoes.{language}.json")["questoes"]
    result = []
    for section in ROLES:
        for q in source[section]:
            if role not in q["perfis"]:
                continue
            if translated is not None:
                item = translated.get(q["id"])
                if item is None:
                    continue
                options = [item["opcoes"][str(i)] for i in range(4)]
                q = dict(q, pergunta=item["pergunta"], opcoes=options,
                         explicacao=item["explicacao"])
            result.append(q)
    return result


def assemble(pool, count, seed=None):
    """Sample without replacement. Spread levels and answer letters evenly."""
    if not 1 <= count <= len(pool):
        raise ValueError(f"Requested {count} questions, but this selection has {len(pool)}. "
                         "Change the count, profession or language.")
    rng = random.Random(seed)
    groups = {level: [] for level in LEVELS}
    for q in pool:
        groups[q["dificuldade"]].append(q)
    for group in groups.values():
        rng.shuffle(group)
    selected = []
    while len(selected) < count:
        levels = [level for level in LEVELS if groups[level]]
        rng.shuffle(levels)
        for level in levels[:count - len(selected)]:
            selected.append(groups[level].pop())
    slots = (list(range(4)) * (count // 4)) + rng.sample(range(4), count % 4)
    rng.shuffle(slots)
    result = []
    for q, slot in zip(selected, slots):
        order = [i for i in range(4) if i != q["correta"]]
        rng.shuffle(order)
        order.insert(slot, q["correta"])
        result.append(dict(q, opcoes=[q["opcoes"][i] for i in order], correta=slot))
    return result


def main():
    notices = read(DATA / "notices.json")
    cli = argparse.ArgumentParser(description=__doc__)
    cli.add_argument("--language", choices=sorted(notices), default="en")
    cli.add_argument("--role", choices=ROLES, default="medico")
    cli.add_argument("--count", type=int, default=6)
    cli.add_argument("--seed", type=int, help="Repeat a selection on the same Python version")
    args = cli.parse_args()
    print("DoseMaster AI-Quiz | Educational drafts for physician review only.")
    print("Do not use for patient care.")
    for warning in notices[args.language]:
        print(warning)
    pool = load_questions(args.language, args.role)
    try:
        quiz = assemble(pool, args.count, args.seed)
    except ValueError as error:
        cli.error(str(error))
    for number, question in enumerate(quiz, 1):
        print(f"\n{number}. {question['pergunta']}")
        for index, option in enumerate(question["opcoes"]):
            print(f"  {LETTERS[index]}. {option}")
    print("\nAnswer key and explanations")
    for number, q in enumerate(quiz, 1):
        print(f"\n{number}. {LETTERS[q['correta']]}  [{q['id']}]\n{q['explicacao']}")


if __name__ == "__main__":
    main()
