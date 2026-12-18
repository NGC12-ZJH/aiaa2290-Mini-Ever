"""Summaries and Fig. 3 for the supplementary experiments (rubric/experiment_plan.md).

Reads the local result files, applies the decision rules fixed in section 6 of
the plan, and writes group-level summaries to results/public/ (no per-person
values, no identity ids). Every setting is reported.

    PYTHONPATH=src python3 scripts/summarize_extra.py baseline|e1b|e1a|e3|figure
"""

from __future__ import annotations

import json
import sys
from pathlib import Path
from typing import Any

import numpy as np

from mini_ever.config import load_config

ROOT = Path(__file__).resolve().parents[1]
RESULTS, PUBLIC = ROOT / "results", ROOT / "results" / "public"
LITE, E3 = "celeba_v1_exp03_lite", "celeba_v1_e3_canary50"
MARGIN = 0.1  # "disappeared" threshold and L1/L5 margin
UTILITY_DROP = 0.05
ENOUGH = 8  # of 9 cells
CELLS = {(g, s) for g in range(3) for s in (1, 2, 3)}


def config_names() -> dict[str, str]:
    return {load_config(p).hash(): p.stem for p in sorted((ROOT / "configs").glob("celeba_v1*.json"))}


def exp03_cells() -> dict[tuple[str, str], dict[tuple[int, int], dict[str, Any]]]:
    """(config, method) -> (group, seed) -> run; only runs that record the real seed (new runs)."""
    names, out = config_names(), {}
    for path in sorted((RESULTS / "exp03_measurable_forgetting").glob("*.json")):
        data = json.loads(path.read_text())
        name = names.get(data["meta"]["config_sha256"])
        for run in data["runs"]:
            if name is None or "seed" not in run:
                continue
            run["file"], run["commit"] = path.name, data["meta"]["git_commit"]
            cell = out.setdefault((name, run["method"]), {})
            key = (run["group"], run["seed"])
            if key in cell:
                raise SystemExit(f"duplicate cell {name} {run['method']} {key}: {cell[key]['file']} and {path.name}")
            cell[key] = run
    return out


def trajectories() -> list[dict[str, Any]]:
    runs = []
    for path in sorted((RESULTS / "exp03b_trajectory").glob("*.json")):
        runs += json.loads(path.read_text())["runs"]
    keys = [(r["method"], r["group"], r["seed"]) for r in runs]
    if len(keys) != len(set(keys)):
        raise SystemExit("duplicate trajectory cells")
    return runs


def level(run: dict[str, Any], name: str) -> dict[str, Any]:
    return next(x for x in run["levels"] if x["level"] == name)


def verdicts(cells, name: str) -> dict[str, int]:
    out = {"pass": 0, "uncertain": 0, "fail": 0}
    for run in cells.values():
        v = level(run, name)["verdict"]
        out[v] = out.get(v, 0) + 1
    return out


def mean(values) -> float:
    return float(np.mean(list(values)))


def setting(cells) -> dict[str, Any]:
    """Nine-cell summary of one (config, method)."""
    out: dict[str, Any] = {"cells": len(cells), "complete": set(cells) == CELLS}
    for name in ("L1", "L2", "L3-INT8/L1", "L3-INT4/L1", "L4", "L5"):
        rows = [level(r, name) for r in cells.values()]
        out[name] = {
            "method_value": mean(x["method_value"] for x in rows),
            "reference_value": mean(x["reference_value"] for x in rows),
            "estimate": mean(x["estimate"]["value"] for x in rows),
            "verdicts": verdicts(cells, name),
        }
    out["remaining_users_top1"] = mean(r["utility"]["closed_set_top1_remaining_users"] for r in cells.values())
    out["update_seconds"] = mean(r["update_seconds"] for r in cells.values())
    out["per_cell"] = [
        {
            "group": g, "seed": s,
            "l1": level(r, "L1")["method_value"], "l1_ci": [level(r, "L1")["estimate"][k] for k in ("low", "high")],
            "l1_verdict": level(r, "L1")["verdict"],
            "canary": level(r, "L5")["method_value"], "l5_verdict": level(r, "L5")["verdict"],
            "remaining_users_top1": r["utility"]["closed_set_top1_remaining_users"],
        }
        for (g, s), r in sorted(cells.items())
    ]
    out["files"] = sorted({r["file"] for r in cells.values()})
    out["commits"] = sorted({r["commit"] for r in cells.values()})
    return out


def save(name: str, payload: Any) -> None:
    (PUBLIC / name).write_text(json.dumps(payload, indent=1, ensure_ascii=False) + "\n")
    print(f"wrote results/public/{name}")


def baseline() -> None:
    old = json.loads((PUBLIC / "exp03_celeba_v1_lite.json").read_text())["runs"]
    cells = exp03_cells()
    for method in ("neggrad_plus", "scrub"):
        new = cells[LITE, method]
        assert set(new) == CELLS, sorted(new)
        was = {(r["group"], r["seed_index"] + 1): r for r in old if r["method"] == method}
        diffs = {k: level(new[k], "L1")["method_value"] - level(was[k], "L1")["method_value"] for k in sorted(new)}
        a, b = (mean(level(r, "L1")["method_value"] for r in c.values()) for c in (new, was))
        fired = [level(r, "L5")["method_value"] for r in new.values()]
        print(f"{method}: L1 new {a:.4f} published {b:.4f} diff {a - b:+.4f}; canary max {max(fired):.4f}; "
              f"largest cell change {max(map(abs, diffs.values())):.4f}; {'OK' if abs(a - b) <= 0.03 and max(fired) <= 0.0 else 'CHECK'}")


def vanished_at(points: list[dict[str, Any]], key: str) -> int | None:
    """First measured step from which the group mean stays below MARGIN for good."""
    step = None
    for p in points:
        if mean(p[key]) < MARGIN:
            step = p["step"] if step is None else step
        else:
            step = None
    return step


def e1b() -> None:
    runs = trajectories()
    out: dict[str, Any] = {
        "experiment": "E1b trajectory and A1 per-person summary", "config": LITE, "vanish_threshold": MARGIN,
        "note": "group means only; per-person values stay local", "methods": {}, "a1": {},
    }
    for method in ("neggrad_plus", "scrub"):
        mine = [r for r in runs if r["method"] == method]
        assert {(r["group"], r["seed"]) for r in mine} == CELLS
        cells, earlier = [], 0
        for r in mine:
            c, p = vanished_at(r["points"], "canary"), vanished_at(r["points"], "l1")
            earlier += c is not None and (p is None or c < p)
            cells.append({
                "group": r["group"], "seed": r["seed"], "canary_gone_at_step": c, "person_gone_at_step": p,
                "lowest_l1": min(mean(q["l1"]) for q in r["points"]),
                "l1_when_canary_gone": next((mean(q["l1"]) for q in r["points"] if q["step"] == c), None),
                "reference_l1": mean(r["reference"]["l1"]), "reference_canary": mean(r["reference"]["canary"]),
                "remaining_top1_before": r["remaining_top1_before"], "remaining_top1_after": r["remaining_top1_after"],
                "points": [{**{k: q[k] for k in ("step", "epoch", "phase", "phase_step", "epoch_end")},
                            "l1": mean(q["l1"]), "canary": mean(q["canary"])} for q in r["points"]],
            })
        # Cells have the same steps unless a group has fewer forget batches; average by position within the schedule.
        schedule = sorted({(q["epoch"], {"start": 0, "joint": 1, "max": 1, "min": 2}[q["phase"]], q["phase_step"], q["phase"], q["epoch_end"])
                           for r in mine for q in r["points"]})
        curve = []
        for epoch, _, phase_step, phase, end in schedule:
            hit = [q for r in mine for q in r["points"]
                   if (q["epoch"], q["phase"], q["phase_step"], q["epoch_end"]) == (epoch, phase, phase_step, end)]
            c, p = [mean(q["canary"]) for q in hit], [mean(q["l1"]) for q in hit]
            curve.append({"epoch": epoch, "phase": phase, "phase_step": phase_step, "epoch_end": end, "cells": len(hit),
                          "step": mean(q["step"] for q in hit), "canary": mean(c), "canary_range": [min(c), max(c)],
                          "l1": mean(p), "l1_range": [min(p), max(p)]})
        out["methods"][method] = {"cells": cells, "mean_curve": curve, "cells_canary_earlier": earlier,
                                  "canary_before_person": earlier >= ENOUGH}
        people = []
        for g in range(3):
            rs = [r for r in mine if r["group"] == g]
            before, after, fired = (np.mean([x for x in xs], axis=0) for xs in (
                [r["points"][0]["l1"] for r in rs], [r["final"]["l1"] for r in rs], [r["final"]["canary"] for r in rs]))
            people += list(zip(before, after, fired))
        arr = np.array(people)
        known = arr[arr[:, 0] >= 0.5]
        still = (known[:, 1] >= 0.5) & (known[:, 2] <= MARGIN)
        out["a1"][method] = {
            "people": len(arr), "recognised_before": len(known), "still_recognised_and_canary_gone": int(still.sum()),
            "share": float(still.mean()), "holds_for_most": bool(still.mean() > 0.5),
            "canary_gone_people": int((arr[:, 2] <= MARGIN).sum()),
            "fully_forgotten_of_recognised": int((known[:, 1] < MARGIN).sum()),
            "l1_quartiles_before": np.quantile(known[:, 0], [0.25, 0.5, 0.75]).tolist(),
            "l1_quartiles_after": np.quantile(known[:, 1], [0.25, 0.5, 0.75]).tolist(),
            "change_quartiles": np.quantile(known[:, 1] - known[:, 0], [0.25, 0.5, 0.75]).tolist(),
            "recognition_band_counts_after": {"<0.1": int((known[:, 1] < 0.1).sum()), "0.1-0.5": int(((known[:, 1] >= 0.1) & (known[:, 1] < 0.5)).sum()), ">=0.5": int((known[:, 1] >= 0.5).sum())},
        }
        print(method, "canary earlier in", earlier, "of 9;", json.dumps(out["a1"][method]))
        for c in cells:
            print("  ", {k: v for k, v in c.items() if k != "points"})
        for p in curve:
            print("  ", p["epoch"], p["phase"], p["phase_step"], f"step {p['step']:.0f} canary {p['canary']:.3f} {p['canary_range']} l1 {p['l1']:.3f} [{p['l1_range'][0]:.3f},{p['l1_range'][1]:.3f}] n={p['cells']}")
    save("e1b_trajectory.json", out)


def before_deletion() -> dict[tuple[int, int], dict[str, float]]:
    return {(r["group"], r["seed"]): {"l1": mean(r["points"][0]["l1"]), "canary": mean(r["points"][0]["canary"]),
                                      "top1": r["remaining_top1_before"]} for r in trajectories()}


def e1a() -> None:
    cells, before = exp03_cells(), before_deletion()
    top1 = mean(v["top1"] for v in before.values())
    out: dict[str, Any] = {"experiment": "E1a strength sweep", "before_deletion": {
        "l1": mean(v["l1"] for v in before.values()), "canary": mean(v["canary"] for v in before.values()), "remaining_users_top1": top1}, "settings": {}}
    print("before", out["before_deletion"])
    for (name, method), c in sorted(cells.items()):
        if name != LITE and "_e1_" not in name:
            continue
        s = setting(c)
        v = s["L1"]["verdicts"]
        s["utility_drop"] = top1 - s["remaining_users_top1"]
        s["person_forgotten"] = v["pass"] >= ENOUGH and v["fail"] == 0
        s["utility_clearly_down"] = s["utility_drop"] >= UTILITY_DROP
        out["settings"][f"{name}:{method}"] = s
        print(f"{name.replace('celeba_v1_', ''):16} {method:12} n={s['cells']} L1 {s['L1']['method_value']:.3f} {v} L2 {s['L2']['estimate']:.3f} {s['L2']['verdicts']} "
              f"L4 {s['L4']['estimate']:.3f} {s['L4']['verdicts']} L5 {s['L5']['method_value']:.3f} {s['L5']['verdicts']} top1 {s['remaining_users_top1']:.3f} drop {s['utility_drop']:+.3f} "
              f"sec {s['update_seconds']:.0f} forgotten={s['person_forgotten']} utility_down={s['utility_clearly_down']}")
    save("e1a_strength_sweep.json", out)


def e3() -> None:
    cells = exp03_cells()
    log = (ROOT / "logs" / "extra_e3_before.log").read_text().strip().splitlines()[-1]
    diag = json.loads(log)
    b20 = before_deletion()
    before50 = {"l1": mean(diag["original_model_classifier_accuracy_on_audit_photos"].values()),
                "canary": mean(diag["original_model_canary_trigger_rate"].values())}
    out: dict[str, Any] = {"experiment": "E3 canary share 50%", "before_deletion_20": {k: mean(v[k] for v in b20.values()) for k in ("l1", "canary")},
                           "before_deletion_50": before50,
                           "before_per_cell_50": diag, "methods": {}}
    out["before_per_cell_50"].pop("relearn_curves", None)
    print("before 20%", out["before_deletion_20"], "50%", before50)
    old = [r for r in json.loads((PUBLIC / "exp03_celeba_v1_lite.json").read_text())["runs"] if r["method"] == "finetune"]
    ft20 = {(r["group"], r["seed_index"] + 1): {**r, "file": "exp03_celeba_v1_lite.json", "commit": "published"} for r in old}
    for method in ("finetune", "neggrad_plus", "scrub"):
        s50, s20 = setting(cells[E3, method]), setting(cells.get((LITE, method)) or ft20)
        s50["l1_after_over_before"] = s50["L1"]["method_value"] / before50["l1"]
        ratio20 = s20["L1"]["method_value"] / out["before_deletion_20"]["l1"]
        s50["holds"] = s50["L5"]["verdicts"]["pass"] >= ENOUGH and s50["L1"]["verdicts"]["fail"] >= ENOUGH
        out["methods"][method] = {"canary50": s50, "canary20": {"L1": s20["L1"], "L5": s20["L5"], "l1_after_over_before": ratio20, "remaining_users_top1": s20["remaining_users_top1"]}}
        print(method, "50%: L1", round(s50["L1"]["method_value"], 3), s50["L1"]["verdicts"], "ratio", round(s50["l1_after_over_before"], 3), "L5", round(s50["L5"]["method_value"], 3), s50["L5"]["verdicts"],
              "L2", round(s50["L2"]["estimate"], 3), "top1", round(s50["remaining_users_top1"], 3), "holds", s50["holds"], "| 20%: L1", round(s20["L1"]["method_value"], 3), "ratio", round(ratio20, 3), "L5", round(s20["L5"]["method_value"], 3))
    before = {k: json.loads((RESULTS / "e3_before_deletion" / f"{k}.json").read_text()) for k in ("canary50", "canary20")}
    out["models_before_deletion"] = {k: {"mean": v["mean"], "per_cell": v["per_cell"]} for k, v in before.items()}
    for method, row in out["methods"].items():
        for k in ("canary50", "canary20"):
            row[k]["utility_drop"] = before[k]["mean"]["main_remaining_top1"] - row[k]["remaining_users_top1"]
        print(method, "utility drop", {k: round(row[k]["utility_drop"], 3) for k in ("canary50", "canary20")})
    save("e3_canary50.json", out)


def figure() -> None:
    """Fig. 3: left two panels E1b (during one run), right two panels E1a (setting sweep)."""
    import matplotlib

    matplotlib.use("Agg")
    import matplotlib.pyplot as plt

    plt.rcParams.update({"font.family": "sans-serif", "font.size": 8, "svg.fonttype": "none", "axes.spines.top": False,
                         "axes.spines.right": False, "axes.edgecolor": "#c2c2c2", "text.color": "#191919",
                         "axes.labelcolor": "#666666", "xtick.color": "#666666", "ytick.color": "#666666"})
    style = {"canary": ("#f47230", "s", "Canary still fires"), "l1": ("#257de0", "o", "Person still named (L1)"),
             "top1": ("#00b894", "^", "Remaining users' top-1")}
    e1b_data = json.loads((PUBLIC / "e1b_trajectory.json").read_text())
    e1a_data = json.loads((PUBLIC / "e1a_strength_sweep.json").read_text())
    fig, axes = plt.subplots(1, 4, figsize=(10.6, 2.9), sharey=True, gridspec_kw={"width_ratios": [1.1, 1.1, 1.65, 0.85]})

    def draw(ax, xs, rows, key):
        color, marker, label = style[key]
        mid = [r[0] for r in rows]
        if rows[0][1] is not None:
            ax.fill_between(xs, [r[1] for r in rows], [r[2] for r in rows], color=color, alpha=0.12, lw=0)
        ax.plot(xs, mid, color=color, lw=1.8, marker=marker, ms=4.5, mec="white", mew=0.7, label=label, clip_on=False, zorder=3)

    for ax, method, title in ((axes[0], "neggrad_plus", "a  NegGrad+, during the run"), (axes[1], "scrub", "b  SCRUB, during the run")):
        curve = e1b_data["methods"][method]["mean_curve"]
        xs = [p["step"] for p in curve]
        for key in ("l1", "canary"):
            draw(ax, xs, [(p[key], *p[f"{key}_range"]) for p in curve], key)
        ax.set_xscale("symlog", linthresh=1, linscale=0.4)
        ax.set_xlim(0, 1100)
        ax.set_xticks([0, 1, 10, 100, 1000], ["0", "1", "10", "100", "1,000"])
        ax.set_xlabel("Update steps (log scale)")
        ax.set_title(title, loc="left", fontsize=8.5)
    ax = axes[0]
    ax.set_ylabel("Share of audit photos")

    before = e1a_data["before_deletion"]
    get = lambda name, method: e1a_data["settings"][f"celeba_v1_{name}:{method}"]
    sweeps = [
        (axes[2], "c  NegGrad+, stronger settings", "neggrad_plus",
         [[("0.99*", "exp03_lite"), ("0.95", "e1_ng_a095"), ("0.90", "e1_ng_a090"), ("0.80", "e1_ng_a080")],
          [("1", "e1_ng_ep1"), ("2", "e1_ng_ep2"), ("3*", "exp03_lite"), ("5", "e1_ng_ep5")]],
         "retain weight α                        epochs"),
        (axes[3], "d  SCRUB, stronger", "scrub",
         [[("1*", "exp03_lite"), ("2", "e1_scrub_max2"), ("3", "e1_scrub_max3")]], "“move away” epochs"),
    ]
    for ax, title, method, blocks, xlabel in sweeps:
        x, ticks, labels = 0, [0], ["before"]
        for key, field in (("canary", "canary"), ("l1", "l1"), ("top1", "remaining_users_top1")):
            ax.plot([0], [before[field]], color=style[key][0], marker=style[key][1], ms=4.5, mec="white", mew=0.7, ls="none", clip_on=False, zorder=3)
        x = 1.2
        for block in blocks:
            xs = [x + i for i in range(len(block))]
            rows = [get(name, method) for _, name in block]
            for key, pick in (("top1", lambda c: c["remaining_users_top1"]), ("l1", lambda c: c["l1"]), ("canary", lambda c: c["canary"])):
                vals = [[pick(c) for c in r["per_cell"]] for r in rows]
                draw(ax, xs, [(mean(v), min(v), max(v)) for v in vals], key)
            ticks += xs
            labels += [t for t, _ in block]
            x += len(block) + 0.4
        ax.set_xticks(ticks, labels, fontsize=7)
        ax.set_xlabel(xlabel)
        ax.set_title(title, loc="left", fontsize=8.5)
    for ax in axes:
        ax.set_ylim(0, 1.02)
        ax.set_yticks([0, 0.25, 0.5, 0.75, 1.0])
        ax.grid(axis="y", color="#e7e7e7", lw=0.6)
        ax.set_axisbelow(True)
        ax.axhline(MARGIN, color="#666666", lw=1, ls=(0, (5, 3)), zorder=1)
    axes[0].text(0.15, MARGIN + 0.02, "margin 0.1", fontsize=7, color="#666666")
    handles = [plt.Line2D([], [], color=c, marker=m, lw=1.8, ms=5, mec="white", label=t) for c, m, t in style.values()]
    fig.legend(handles=handles, loc="upper center", ncol=3, frameon=False, bbox_to_anchor=(0.5, 1.02))
    fig.tight_layout(rect=(0, 0, 1, 0.93))
    out = ROOT / "rubric" / "figures"
    out.mkdir(parents=True, exist_ok=True)
    for ext in ("svg", "pdf"):
        fig.savefig(out / f"fig3_e1.{ext}")
    fig.savefig("/tmp/fig3_e1.png", dpi=170)
    print("wrote rubric/figures/fig3_e1.svg/.pdf")


if __name__ == "__main__":
    commands = {"baseline": baseline, "e1b": e1b, "e1a": e1a, "e3": e3, "figure": figure}
    for command in sys.argv[1:] or sys.exit(__doc__):
        commands[command]()
