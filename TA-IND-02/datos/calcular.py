"""Genera los cálculos a partir de las respuestas anonimizadas."""
import csv
import math
import re
from collections import Counter, defaultdict
from pathlib import Path
from statistics import mean

DATA = Path(__file__).resolve().parent
MATRIX = ("QAAAO", "RIIIM", "RIIIM", "RIIIM", "RRRRQ")
FEATURES = "RF02 RF04 RF06 RF08 RF09 RF10 RF11 RC01".split()
CLASSES = "MSCW"
KANO = "AOMIRQ"


def read(filename):
    with (DATA / filename).open(encoding="utf-8-sig", newline="") as file:
        return list(csv.DictReader(file))


def write(filename, columns, rows):
    with (DATA / filename).open("w", encoding="utf-8", newline="") as file:
        writer = csv.writer(file)
        writer.writerow(columns)
        writer.writerows(rows)


def code(value):
    if not re.fullmatch(r"P[0-9]+", value):
        raise ValueError("Use un código anónimo como P01 para cada persona.")
    return value


def ranks(ids, scores):
    counts = Counter(scores.values())
    by_score = {}
    position = 1
    for score in sorted(counts, reverse=True):
        by_score[score] = position + (counts[score] - 1) / 2
        position += counts[score]
    return {item: by_score[scores[item]] for item in ids}


def spearman(ids, first, second):
    x = [first[item] for item in ids]
    y = [second[item] for item in ids]
    dx = [value - mean(x) for value in x]
    dy = [value - mean(y) for value in y]
    denominator = math.sqrt(sum(i*i for i in dx) * sum(j*j for j in dy))
    return sum(i*j for i, j in zip(dx, dy)) / denominator if denominator else None


def main():
    plan = read("moscow.csv")
    ids = [row["id"] for row in plan]
    rank_m = ranks(ids, {row["id"]: 4 - CLASSES.index(row["categoria"]) for row in plan})
    effort = Counter()
    for row in plan:
        effort[row["categoria"]] += int(row["jornadas"])
    total = sum(effort.values())
    window = total - effort["W"]
    print(f"Must: {effort['M']}/{total} catálogo, {effort['M']}/{window} ventana.")

    replies = defaultdict(dict)
    pairs = []
    for row in read("kano.csv"):
        person, item = code(row["participante"]), row["caracteristica"]
        if item not in FEATURES or item in replies[person]:
            raise ValueError(f"Característica incorrecta o repetida para {person}: {item}")
        f, d = int(row["funcional"]), int(row["disfuncional"])
        if not (1 <= f <= 5 and 1 <= d <= 5):
            raise ValueError(f"Escala fuera del rango 1–5 para {person}, {item}")
        category = MATRIX[f - 1][d - 1]
        replies[person][item] = category
        pairs.append([person, item, f, d, category])
    if any(set(items) != set(FEATURES) for items in replies.values()):
        raise ValueError("Cada persona de Kano debe tener las ocho características.")
    if len(replies) < 5:
        raise ValueError("Se requieren al menos cinco respuestas completas de Kano.")

    ballots = set()
    totals = dict.fromkeys(ids, 0)
    for row in read("votacion.csv"):
        person = code(row["participante"])
        points = {item: int(row[item]) for item in ids}
        if person in ballots or min(points.values()) < 0 or sum(points.values()) != 100:
            raise ValueError(f"Papeleta duplicada o suma distinta de 100 puntos: {person}")
        ballots.add(person)
        for item, score in points.items():
            totals[item] += score
    if len(ballots) < 3:
        raise ValueError("Se requieren al menos tres papeletas válidas.")

    rank_v = ranks(ids, totals)
    rho = spearman(ids, rank_m, rank_v)
    ordered = sorted(ids, key=lambda item: (rank_v[item], item))
    comparison = [[item, totals[item], rank_m[item], rank_v[item],
                   rank_m[item] - rank_v[item]] for item in ordered]
    frequencies = []
    for item in FEATURES:
        counts = Counter(answers[item] for answers in replies.values())
        modes = "/".join(c for c in KANO if counts[c] == max(counts.values()))
        frequencies.append([item, *(counts[c] for c in KANO), modes, rank_m[item], rank_v[item]])
    write("kano_pares.csv", ["participante", "caracteristica", "funcional", "disfuncional", "clase"], pairs)
    write("kano_frecuencias.csv", ["id", *KANO, "moda", "rango_moscow", "rango_votacion"], frequencies)
    write("comparacion.csv", ["id", "puntos", "rango_moscow", "rango_votacion", "diferencia"], comparison)
    summary = "indefinido por un eje constante" if rho is None else f"{rho:.4f}".replace(".", ",")
    write("spearman.csv", ["n", "rho"], [[len(ids), "" if rho is None else rho]])
    rendered = [
        r"\textbf{Resultados con datos simulados.} ",
        f"Kano: {len(replies)} cuestionarios simulados. Votación: {len(ballots)} papeletas simuladas. ",
        f"Spearman: {summary}. El cruce de las tres técnicas consta en la tabla~\\ref{{cruce}}. ",
        r"El orden completo figura en \texttt{datos/comparacion.csv}.",
        r"\begin{table}[H]\small\centering",
        r"\caption{Cruce de Kano con los rangos de las otras técnicas}\label{cruce}",
        r"\begin{tabular}{lrrrrrrlrr}\toprule",
        r"ID & A & O & M & I & R & Q & Moda & MoSCoW & Voto\\\midrule",
        *(" & ".join(str(value).replace(".", ",") for value in row) + r"\\" for row in frequencies),
        r"\bottomrule\end{tabular}\end{table}",
    ]
    (DATA / "resultados.tex").write_text("\n".join(rendered) + "\n", encoding="utf-8")
    print(f"Spearman: {summary}.")


if __name__ == "__main__":
    try:
        main()
    except (ValueError, KeyError, TypeError) as error:
        raise SystemExit(str(error)) from None

