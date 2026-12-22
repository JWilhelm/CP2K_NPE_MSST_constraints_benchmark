#!/usr/bin/env python3
"""Evaluate all runs of outputs_current_master_np*/, outputs_first_pull_request_np*/ and outputs_both_pull_requests_np*/
and write table_all_cases.md.

A run is "right" if
  (1) it reaches the last MD step within 60 s without an abort,
  (2) the conserved quantity never deviates by more than 0.5 meV per atom from its value at step 0, and
  (3) every constrained distance in every printed frame agrees with its constraint value within 1.0E-5 angstrom.
Otherwise it is "hangs" (stopped after 60 s), "aborts" (CP2K error message) or "wrong" (ended, but (2) or (3) violated).
Usage: python3 make_table.py
"""
import math
import os

import make_inputs

HERE = os.path.dirname(os.path.abspath(__file__))
HARTREE_IN_MEV = 27211.386245988
MAX_DEVIATION_CONSERVED = 0.5  # meV per atom
MAX_DEVIATION_DISTANCE = 1.0e-5  # angstrom
BUILDS = [("current_master", "current CP2K master"),
          ("first_pull_request", "first pull request (NPE_F, NPE_I)"),
          ("both_pull_requests", "both pull requests (also MSST, MSST_DAMPED)")]


def read_energy_file(path):
    """Last step and largest deviation of the conserved quantity from step 0 in Hartree."""
    if not os.path.exists(path):
        return None, None
    rows = [l.split() for l in open(path) if l.strip() and not l.startswith("#")]
    if not rows:
        return None, None
    values = [float(r[5]) for r in rows]
    if any(math.isnan(v) for v in values):
        return int(rows[-1][0]), math.nan
    return int(rows[-1][0]), max(abs(v - values[0]) for v in values)


def read_trajectory(path):
    frames = []
    if not os.path.exists(path):
        return frames
    lines = open(path).read().split("\n")
    position = 0
    while position < len(lines) and lines[position].strip():
        natom = int(lines[position])
        block = lines[position + 2:position + 2 + natom]
        if len(block) < natom or not block[-1].strip():
            break
        frames.append([[float(x) for x in l.split()[1:4]] for l in block])
        position += natom + 2
    return frames


def largest_distance_deviation(frames, molecule_size, pairs):
    worst = 0.0
    for frame in frames:
        for first in range(0, len(frame), molecule_size):
            for i, j, d in pairs:
                deviation = abs(math.dist(frame[first + i], frame[first + j]) - d)
                if math.isnan(deviation):
                    return math.nan
                worst = max(worst, deviation)
    return worst


def abort_message(path):
    """Text of the CP2K abort box without the drawn figure at its left side."""
    if not os.path.exists(path):
        return "no output"
    lines = open(path, errors="replace").read().split("\n")
    for number, line in enumerate(lines):
        if "[ABORT]" in line:
            words = []
            for l in lines[number + 1:]:
                if l.startswith(" ****"):
                    break
                text = l.strip().strip("*").strip()
                for figure in ("\\___/", "O/|", "/| |", "/ \\", "|"):
                    if text.startswith(figure):
                        text = text[len(figure):].strip()
                        break
                if text:
                    words.append(text)
            return " ".join(words)
    return "ended without the last MD step"


def evaluate(build, case, ranks, system):
    folder = os.path.join(HERE, "outputs_%s_np%d" % (build, ranks))
    exit_file = os.path.join(folder, case + ".exit")
    if not os.path.exists(exit_file):
        return dict(result="not run", detail="", conserved=None, distance=None)
    code = int(open(exit_file).read().split()[0])
    last_step, deviation = read_energy_file(os.path.join(folder, case + "-1.ener"))
    natom = sum(len(m) for m in system["mols"])
    conserved = None if deviation is None else deviation * HARTREE_IN_MEV / natom
    frames = read_trajectory(os.path.join(folder, case + "-pos-1.xyz"))
    distance = None
    if system["pairs"] and frames:
        distance = largest_distance_deviation(frames, len(system["mols"][0]), system["pairs"])
    if code == 124:
        return dict(result="hangs", detail="in MD step %d" % ((last_step or 0) + 1), conserved=None, distance=None)
    if code != 0 or last_step != make_inputs.STEPS:
        return dict(result="aborts", detail=abort_message(os.path.join(folder, case + ".out")),
                    conserved=None, distance=None)
    wrong = []
    if math.isnan(conserved):
        wrong.append("energies are NaN")
    elif conserved > MAX_DEVIATION_CONSERVED:
        wrong.append("conserved quantity")
    if distance is not None and not distance <= MAX_DEVIATION_DISTANCE:
        wrong.append("constraints")
    return dict(result="wrong" if wrong else "right", detail=", ".join(wrong), conserved=conserved,
                distance=distance)


def cell(entry):
    text = entry["result"]
    if entry["detail"]:
        text += " (%s)" % entry["detail"]
    conserved = "" if entry["conserved"] is None else "%.3f" % entry["conserved"]
    distance = "" if entry["distance"] is None else "%.1e" % entry["distance"]
    return "%s | %s | %s" % (text, conserved, distance)


def main():
    systems = {s["name"]: s for s in make_inputs.systems()}
    cases = open(os.path.join(HERE, "inputs", "cases.txt")).read().split()
    rows = []
    counts = {}
    for case in cases:
        system = systems[case.split("__")[0]]
        ensemble = case.split("__")[1]
        kind = "constrained" if system["constraint"] else "flexible (control)"
        for ranks in (1, 2):
            entries = [evaluate(build, case, ranks, system) for build, _ in BUILDS]
            rows.append("| %s | %d | %s |" % (case, ranks, " | ".join(cell(entry) for entry in entries)))
            for (build, _), entry in zip(BUILDS, entries):
                key = (kind, ensemble, build)
                counts.setdefault(key, {})
                counts[key][entry["result"]] = counts[key].get(entry["result"], 0) + 1
    with open(os.path.join(HERE, "table_all_cases.md"), "w") as f:
        f.write("# All test cases: constraints together with a barostat\n\n")
        f.write("Made by `make_table.py`. dE = largest deviation of the conserved quantity from its value at "
                "step 0 during the %d MD steps, in meV per atom (limit %.1f). "
                "dd = largest deviation of a constrained distance from its constraint value in all printed "
                "frames, in angstrom (limit %.0e).\n\n" % (make_inputs.STEPS, MAX_DEVIATION_CONSERVED,
                                                           MAX_DEVIATION_DISTANCE))
        f.write("## Counts\n\n| systems | ensemble | runs |")
        for _, title in BUILDS:
            f.write(" %s: right | hangs | aborts | wrong |" % title)
        f.write("\n|---|---|---|" + "---|---|---|---|" * len(BUILDS) + "\n")
        totals = {}
        for kind in ("constrained", "flexible (control)"):
            for ensemble in make_inputs.ENSEMBLES:
                line = "| %s | %s | %d |" % (kind, ensemble, sum(counts[(kind, ensemble, BUILDS[0][0])].values()))
                for build, _ in BUILDS:
                    c = counts[(kind, ensemble, build)]
                    line += " %d | %d | %d | %d |" % (c.get("right", 0), c.get("hangs", 0), c.get("aborts", 0),
                                                      c.get("wrong", 0))
                    for result, number in c.items():
                        totals[(kind, build, result)] = totals.get((kind, build, result), 0) + number
                f.write(line + "\n")
        f.write("\n")
        for kind in ("constrained", "flexible (control)"):
            for build, title in BUILDS:
                number = sum(v for (k, b, _), v in totals.items() if k == kind and b == build)
                f.write("- %s runs, %s: %s of %d\n" % (kind, title, ", ".join(
                    "%d %s" % (v, r) for (k, b, r), v in sorted(totals.items()) if k == kind and b == build),
                    number))
        f.write("\n## All runs\n\n| case | MPI ranks |")
        for _, title in BUILDS:
            f.write(" %s | dE | dd |" % title)
        f.write("\n|---|---|" + "---|---|---|" * len(BUILDS) + "\n")
        f.write("\n".join(rows) + "\n")
    print(open(os.path.join(HERE, "table_all_cases.md")).read().split("## All runs")[0])


if __name__ == "__main__":
    main()
