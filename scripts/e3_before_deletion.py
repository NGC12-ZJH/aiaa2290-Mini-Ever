"""Read-only check behind docs/supplement/E3: how good are the models *before* deletion?

For one config and every group x seed: remaining-user top-1 and the forget
group's prototype score, for the main model and the person reference. Needed
to tell "deletion hurt the other users" from "this model was already worse".
Only cached models are read.

    PYTHONPATH=src python3 scripts/e3_before_deletion.py --config configs/celeba_v1_e3_canary50.json
"""

from __future__ import annotations

import argparse
import json

import numpy as np

from mini_ever.config import load_config
from mini_ever.context import Context
from mini_ever.evaluation import scores as S
from mini_ever.evaluation.utility import closed_set_top1


def main() -> None:
    parser = argparse.ArgumentParser(description=__doc__.splitlines()[0])
    parser.add_argument("--config", required=True)
    args = parser.parse_args()
    ctx = Context.from_config(load_config(args.config))
    rows = []
    for g, ids in enumerate(ctx.manifest.forget_groups):
        remaining = [i for i in ctx.manifest.user_identities if i not in set(ids)]
        others = [i for i in remaining if i not in ctx.manifest.forget_union]
        for s in ctx.seeds:
            row = {"group": g, "seed": s}
            for name, model in (("main", ctx.main_model(s)), ("reference", ctx.person_reference(ids, s))):
                row[f"{name}_remaining_top1"] = closed_set_top1(ctx, model, remaining)
                row[f"{name}_never_in_any_group_top1"] = closed_set_top1(ctx, model, others)
                row[f"{name}_prototype_score"] = float(np.mean(list(S.prototype_scores(ctx, model, ids).values())))
            rows.append(row)
    means = {k: float(np.mean([r[k] for r in rows])) for k in rows[0] if k not in ("group", "seed")}
    print(json.dumps({"config": args.config, "mean": means, "per_cell": rows}))


if __name__ == "__main__":
    main()
