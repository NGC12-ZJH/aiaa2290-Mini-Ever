"""Experiment 3b - what happens *during* approximate unlearning.

Follows NegGrad+ and SCRUB step by step at the configured settings. At each
measuring point two things are read on the forget group's audit photos: how
often the canary still fires (L5) and how often the classifier still names the
person (L1). This shows whether the canary disappears before the people do,
which the end-of-run results of Experiment 3 cannot.

Measuring never changes the run (see ``unlearning.approximate._observe``).

The local result file keeps one value per person (position in the group, no
identity id). Publish only the summary made by ``scripts/summarize_extra.py``.
"""

from __future__ import annotations

from collections.abc import Sequence
from typing import Any

from torch import nn

from mini_ever.context import Context
from mini_ever.data.deletion import person_removed
from mini_ever.evaluation import scores as S
from mini_ever.evaluation.utility import closed_set_top1
from mini_ever.experiments.common import jsonable, select_groups, select_seeds
from mini_ever.unlearning.approximate import StepInfo, neggrad_plus, scrub

NAME = "exp03b_trajectory"
METHODS = {"neggrad_plus": neggrad_plus, "scrub": scrub}

# Fixed in rubric/experiment_plan.md before any run.
STEP_GRID = (0, 1, 2, 3, 5, 7, 10, 15, 20, 30, 50, 75, 100, 150, 200, 300)


def is_measuring_point(info: StepInfo) -> bool:
    """Every "max" step, the step grid within the first epoch, and every epoch end."""
    if info.phase == "max" or info.epoch_end:
        return True
    return info.epoch <= 1 and info.phase_step in STEP_GRID


def run(
    ctx: Context,
    groups: Sequence[int] | None = None,
    seeds: Sequence[int] | None = None,
    methods: Sequence[str] | None = None,
    **_: Any,
) -> dict[str, Any]:
    methods = list(methods or METHODS)
    unknown = set(methods) - set(METHODS)
    if unknown:
        raise ValueError(f"no trajectory for method(s): {sorted(unknown)}")
    if ctx.canary is None:
        raise ValueError("trajectories need canaries")

    out: dict[str, Any] = {"experiment": NAME, "methods": methods, "step_grid": list(STEP_GRID), "runs": []}
    for g in select_groups(ctx, groups):
        ids = ctx.manifest.forget_groups[g]
        remaining = [i for i in ctx.manifest.user_identities if i not in set(ids)]
        trigger, target = ctx.canary.triggers[g], ctx.canary.target_identities[g]

        def measure(model: nn.Module) -> dict[str, list[float]]:
            named = S.classifier_accuracy(ctx, model, ids)
            fired = S.trigger_rates(ctx, model, ids, trigger, target)
            order = sorted(ids)
            return {"l1": [named[i] for i in order], "canary": [fired[i] for i in order]}

        for s in select_seeds(ctx, seeds):
            main = ctx.main_model(s)
            reference = measure(ctx.person_reference(ids, s))
            top1_before = closed_set_top1(ctx, main, remaining)
            for name in methods:
                points: list[dict[str, Any]] = []

                def observer(model: nn.Module, info: StepInfo) -> None:
                    if is_measuring_point(info):
                        points.append({**jsonable(info), **measure(model)})

                output = METHODS[name](ctx, main, person_removed(ctx.manifest, ids), ids, s, observer=observer)
                out["runs"].append(
                    {
                        "group": g,
                        "seed": s,
                        "method": name,
                        "points": points,
                        "final": measure(output.model),
                        "reference": reference,
                        "remaining_top1_before": top1_before,
                        "remaining_top1_after": closed_set_top1(ctx, output.model, remaining),
                    }
                )
                print(f"group {g} seed {s} {name}: {len(points)} points", flush=True)
    ctx.save_result(NAME, out)
    return jsonable(out)
