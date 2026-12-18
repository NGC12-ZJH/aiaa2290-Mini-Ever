"""Figures and appendix tables for report/final, all read from results/public.

    python3 scripts/make_report_figures.py [folder with the full-size case screenshots]
"""

import json
import sys
from pathlib import Path

import matplotlib

matplotlib.use("Agg")
import matplotlib.font_manager
import matplotlib.pyplot as plt

ROOT = Path(__file__).resolve().parents[1]
PUB = ROOT / "results" / "public"
OUT = ROOT / "report" / "final" / "figures"
# Palette of the course presentation: ink, rust, tan (darkened for thin lines), slate
INK, RUST, TAN, SLATE = "#253439", "#B4533C", "#96805F", "#7C898B"
for f in Path("/usr/share/fonts/truetype/winfonts").glob("times*.ttf"):
    matplotlib.font_manager.fontManager.addfont(str(f))
plt.rcParams.update({
    "font.family": "serif", "font.serif": ["Times New Roman", "STIXGeneral"], "mathtext.fontset": "stix", "font.size": 8,
    "pdf.fonttype": 42, "axes.linewidth": 0.6, "axes.labelsize": 8.5, "xtick.labelsize": 7.5, "ytick.labelsize": 7.5,
    "xtick.direction": "in", "ytick.direction": "in", "xtick.top": True, "ytick.right": True,
    "xtick.major.size": 2.5, "ytick.major.size": 2.5, "xtick.major.width": 0.5, "ytick.major.width": 0.5,
    "legend.fontsize": 7.5, "legend.frameon": True, "legend.edgecolor": "0.6", "legend.fancybox": False,
    "legend.framealpha": 1, "patch.linewidth": 0.5, "hatch.linewidth": 0.5, "hatch.color": "white",
})
NAMES = {"output_filter": "Output filter", "finetune": "Fine-tune", "neggrad_plus": "NegGrad+", "scrub": "SCRUB",
         "full_retrain": "Retrain", "sisa": "SISA retrain"}


def load(name):
    return json.loads((PUB / f"{name}.json").read_text())


def mean(v):
    v = list(v)
    return sum(v) / len(v)


def main_runs():
    out = {}
    for run in load("exp03_celeba_v1_lite")["runs"]:
        out.setdefault(run["method"], []).append(run)
    return out


def level(runs, name):
    """(mean method value, mean difference to the reference, verdict counts) over the nine runs."""
    ls = [l for r in runs for l in r["levels"] if l["level"] == name and l["verdict"] in ("pass", "uncertain", "fail")]
    if not ls:
        return None
    return (mean(l["method_value"] for l in ls), mean(l["estimate"]["value"] for l in ls),
            tuple(sum(l["verdict"] == v for l in ls) for v in ("pass", "uncertain", "fail")))


def per_run(runs, name, key):
    return [l["method_value"] if key == "value" else l["estimate"]["value"]
            for r in runs for l in r["levels"] if l["level"] == name and l["verdict"] in ("pass", "uncertain", "fail")]


def std(v):
    m = mean(v)
    return (sum((x - m) ** 2 for x in v) / (len(v) - 1)) ** 0.5


def bars(runs):
    """Four checks for six deletion methods, mean and standard deviation over the nine runs."""
    fig, axes = plt.subplots(2, 1, figsize=(3.25, 3.0), sharex=True, gridspec_kw={"height_ratios": [1.15, 1]})
    short = ["Filter", "Fine-tune", "NegGrad+", "SCRUB", "Retrain", "SISA"]
    for ax, specs, ylabel in (
        (axes[0], (("L1", "value", INK, "", "Naming"), ("L5", "value", RUST, "////", "Canary")), "Rate (%)"),
        (axes[1], (("L2", "diff", TAN, "", "Feature leakage"), ("L4", "diff", SLATE, "\\\\\\\\", "Relearning")), r"Difference to $M_R$")):
        scale = 100 if ylabel.startswith("Rate") else 1
        for k, (name, key, color, hatch, label) in enumerate(specs):
            for i, m in enumerate(NAMES):
                v = per_run(runs[m], name, key)
                x = i + (k - .5) * .36
                if not v:
                    ax.text(x, .02 * ax.get_ylim()[1], "n/a", ha="center", va="bottom", fontsize=6.5, color="0.35"); continue
                mu = mean(v) * scale
                ax.bar(x, mu, .34, color=color, hatch=hatch, edgecolor="white" if hatch else color, lw=0, label=label if i == 0 else None, zorder=3)
                ax.errorbar(x, mu, std(v) * scale, color="black", lw=.6, capsize=1.6, capthick=.6, zorder=4)
                if scale == 100:
                    ax.text(x, mu + std(v) * scale + 2, f"{mu:.0f}", ha="center", va="bottom", fontsize=6.8)
        ax.set_ylabel(ylabel); ax.grid(axis="y", color="0.88", lw=.4); ax.set_axisbelow(True)
        ax.legend(loc="upper right", handlelength=1.3, borderpad=.35, labelspacing=.25)
        ax.tick_params(axis="x", length=0)
    axes[0].set_ylim(0, 124); axes[0].set_yticks([0, 25, 50, 75, 100]); axes[0].axhline(10, color="black", lw=.6, ls=(0, (4, 3)), zorder=5)
    axes[1].set_ylim(-.02, .62); axes[1].axhline(.1, color="black", lw=.6, ls=(0, (4, 3)), zorder=5); axes[1].axhline(0, color="black", lw=.4)
    axes[1].set_xticks(range(6), short); axes[1].set_xlim(-.5, 5.5)
    axes[0].text(.015, .96, "(a)", transform=axes[0].transAxes, va="top", fontsize=8.5); axes[1].text(.015, .96, "(b)", transform=axes[1].transAxes, va="top", fontsize=8.5)
    fig.tight_layout(pad=.2, h_pad=.4); fig.savefig(OUT / "checks.pdf"); plt.close(fig)


STYLE = {"name": dict(color=INK, marker="o", ls="-"), "canary": dict(color=RUST, marker="s", ls="--"), "others": dict(color=TAN, marker="^", ls="-.")}
LABEL = {"name": "Naming", "canary": "Canary", "others": "Other users (top-1)"}


def line(ax, xs, rows, key):
    s = STYLE[key]
    if rows[0][1] is not None:
        ax.fill_between(xs, [100 * r[1] for r in rows], [100 * r[2] for r in rows], color=s["color"], alpha=.15, lw=0)
    ax.plot(xs, [100 * r[0] for r in rows], lw=1.1, ms=3, mfc="white", mew=.8, label=LABEL[key], clip_on=False, zorder=3, **s)


def dynamics():
    b, a = load("e1b_trajectory"), load("e1a_strength_sweep")
    fig, axes = plt.subplots(1, 4, figsize=(6.875, 1.95), sharey=True, gridspec_kw={"width_ratios": [1.2, 1.2, 1, .85]})
    for ax, m in ((axes[0], "neggrad_plus"), (axes[1], "scrub")):
        c = b["methods"][m]["mean_curve"]; xs = [p["step"] for p in c]
        line(ax, xs, [(p["l1"], *p["l1_range"]) for p in c], "name"); line(ax, xs, [(p["canary"], *p["canary_range"]) for p in c], "canary")
        ax.set_xscale("symlog", linthresh=1, linscale=.4); ax.set_xlim(0, 1100)
        ax.set_xticks([0, 1, 10, 100, 1000], ["0", "1", "$10$", "$10^2$", "$10^3$"]); ax.minorticks_off()
    get = lambda n, m: a["settings"][f"celeba_v1_{n}:{m}"]
    for ax, m, s in ((axes[2], "neggrad_plus", [("0.99", "exp03_lite"), ("0.95", "e1_ng_a095"), ("0.90", "e1_ng_a090"), ("0.80", "e1_ng_a080")]),
                     (axes[3], "scrub", [("1", "exp03_lite"), ("2", "e1_scrub_max2"), ("3", "e1_scrub_max3")])):
        xs = range(len(s)); d = [get(n, m) for _, n in s]
        line(ax, xs, [(r["L1"]["method_value"], None, None) for r in d], "name"); line(ax, xs, [(r["L5"]["method_value"], None, None) for r in d], "canary")
        line(ax, xs, [(r["remaining_users_top1"], None, None) for r in d], "others")
        ax.set_xticks(list(xs), [x for x, _ in s]); ax.set_xlim(-.25, len(s) - .75)
    for ax, lab in zip(axes, ("Update step\n(a) NegGrad+", "Update step\n(b) SCRUB", "Retain weight $\\alpha$\n(c) NegGrad+", "Max epochs\n(d) SCRUB")):
        ax.set_ylim(0, 105); ax.set_yticks([0, 25, 50, 75, 100]); ax.set_xlabel(lab, linespacing=1.35)
        ax.grid(color="0.9", lw=.4); ax.set_axisbelow(True); ax.axhline(10, color="black", lw=.6, ls=":", zorder=1)
    axes[0].set_ylabel("Rate (%)")
    h, l = axes[2].get_legend_handles_labels()
    fig.legend(h, l, loc="upper center", ncol=3, bbox_to_anchor=(.53, 1.0), handlelength=2.4, borderpad=.3, columnspacing=1.6)
    fig.tight_layout(pad=.25, rect=(0, 0, 1, .9), w_pad=.5); fig.savefig(OUT / "dynamics.pdf"); plt.close(fig)


def tradeoff(runs):
    """Naming after deletion against the accuracy of other users, every setting at 20% canary photos."""
    a = load("e1a_strength_sweep"); fig, ax = plt.subplots(figsize=(3.25, 2.15))
    pts = {m: [(100 * s["L1"]["method_value"], 100 * s["remaining_users_top1"]) for k, s in a["settings"].items() if k.endswith(m)] for m in ("neggrad_plus", "scrub")}
    top = lambda m: 100 * mean(r["utility"]["closed_set_top1_remaining_users"] for r in runs[m])
    kw = dict(s=24, lw=.9, zorder=3, clip_on=False)
    ax.scatter(*zip(*pts["neggrad_plus"]), marker="o", fc=INK, ec=INK, label="NegGrad+ (7)", **kw)
    ax.scatter(*zip(*pts["scrub"]), marker="D", fc=TAN, ec=TAN, label="SCRUB (3)", **{**kw, "s": 20})
    ax.scatter(0, top("full_retrain"), marker="*", fc=SLATE, ec=SLATE, label="Retrain", **{**kw, "s": 60})
    ax.scatter([100 * a["before_deletion"]["l1"]], [100 * a["before_deletion"]["remaining_users_top1"]], marker="s", fc="white", ec=RUST, label="Before deletion", **kw)
    ax.scatter([100 * level(runs["finetune"], "L1")[0]], [top("finetune")], marker="^", fc="white", ec=RUST, label="Fine-tune", **kw)
    ax.scatter([0], [top("output_filter")], marker="v", fc="white", ec=RUST, label="Filter", **{**kw, "s": 34, "zorder": 4})
    ax.axvline(10, color="black", lw=.6, ls=":"); ax.text(11, 35.3, "margin", fontsize=7)
    ax.set_xlim(-3, 80); ax.set_ylim(34, 62); ax.set_xlabel("Naming after deletion (%)"); ax.set_ylabel("Other users, top-1 (%)")
    ax.grid(color="0.9", lw=.4); ax.set_axisbelow(True)
    ax.legend(loc="lower right", ncol=2, handletextpad=.2, columnspacing=.8, borderpad=.4, labelspacing=.35)
    fig.tight_layout(pad=.2); fig.savefig(OUT / "tradeoff.pdf"); plt.close(fig)
    print(pts)


def tables(runs):
    v = lambda c: "/".join(map(str, c[2])) if c else "n/a"
    num = lambda x: f"{0.0 if abs(x) < 5e-4 else x:.3f}".replace("-", "$-$")
    rows = []
    for m in NAMES:
        r = runs[m]; cells = []
        for k in ("L1", "L5", "L2", "L3-INT8/L1", "L3-INT4/L1", "L4"):
            c = level(r, k); cells.append(f"{num(c[1])} ({v(c)})" if c else "n/a")
        top, sec = mean(x["utility"]["closed_set_top1_remaining_users"] for x in r), mean(x["update_seconds"] for x in r)
        rows.append(" & ".join([NAMES[m], *cells, f"{top:.3f}", f"{sec:.0f}" if sec > 1 else "$<$1"]) + r" \\")
    (OUT / "tab_main.tex").write_text("\n".join(rows) + "\n\\bottomrule\n")
    a = load("e1a_strength_sweep"); s = a["settings"]; rows = []
    for label, key in (("NegGrad+, 1 epoch", "e1_ng_ep1:neggrad_plus"), ("NegGrad+, 2 epochs", "e1_ng_ep2:neggrad_plus"),
                       (r"NegGrad+, main ($\alpha{=}0.99$, 3 ep.)", "exp03_lite:neggrad_plus"), ("NegGrad+, 5 epochs", "e1_ng_ep5:neggrad_plus"),
                       (r"NegGrad+, $\alpha{=}0.95$", "e1_ng_a095:neggrad_plus"), (r"NegGrad+, $\alpha{=}0.90$", "e1_ng_a090:neggrad_plus"),
                       (r"NegGrad+, $\alpha{=}0.80$", "e1_ng_a080:neggrad_plus"), ("SCRUB, main (1 max epoch)", "exp03_lite:scrub"),
                       ("SCRUB, 2 max epochs", "e1_scrub_max2:scrub"), ("SCRUB, 3 max epochs", "e1_scrub_max3:scrub")):
        d = s["celeba_v1_" + key]; q = lambda k: "/".join(str(d[k]["verdicts"][x]) for x in ("pass", "uncertain", "fail"))
        rows.append(" & ".join([label, f"{d['L1']['method_value']:.3f} ({q('L1')})", f"{d['L5']['method_value']:.3f} ({q('L5')})",
                                f"{d['L2']['estimate']:.2f} ({q('L2')})", f"{d['L2']['method_value']:.3f}", f"{num(d['L4']['estimate'])} ({q('L4')})",
                                f"{d['remaining_users_top1']:.3f}", f"{d['update_seconds']:.0f}"]) + r" \\")
    (OUT / "tab_sweep.tex").write_text("\n".join(rows) + "\n\\bottomrule\n")
    e = load("e3_canary50"); rows = []
    for m in ("finetune", "neggrad_plus", "scrub"):
        for share, k in (("20\\%", "canary20"), ("50\\%", "canary50")):
            d = e["methods"][m][k]; q = lambda n: "/".join(str(d[n]["verdicts"][x]) for x in ("pass", "uncertain", "fail"))
            rows.append(" & ".join([NAMES[m] if share[0] == "2" else "", share, f"{d['L1']['method_value']:.3f} ({q('L1')})", f"{d['l1_after_over_before']:.0%}".replace("%", r"\%"),
                                    f"{d['L5']['method_value']:.2f} ({q('L5')})", f"${-d['utility_drop']:+.3f}$"]) + r" \\")
    (OUT / "tab_share.tex").write_text("\n".join(rows) + "\n\\bottomrule\n")


def cases(folder):
    from PIL import Image

    def crop(name, boxes, out, bg="white"):
        im = Image.open(Path(folder) / name).convert("RGB"); parts = [im.crop(b) for b in boxes]
        w, h = max(p.width for p in parts), sum(p.height for p in parts)
        page = Image.new("RGB", (w, h), bg); y = 0
        for p in parts: page.paste(p, (0, y)); y += p.height
        page.save(OUT / out, "PDF", resolution=600, quality=93)
        print(out, w, h, round(w / h, 2))
    crop("n3.png", [(20, 10, 1440, 135), (20, 565, 1440, 815), (20, 1335, 1440, 1530)], "case_iruda.pdf")
    crop("nbc2.png", [(30, 575, 1660, 1420)], "case_ever.pdf")
    crop("order.png", [(120, 52, 1500, 440)], "case_order.pdf")
    crop("tc2.png", [(862, 1080, 1952, 1645)], "case_mayer.pdf")
    crop("l3.png", [(10, 235, 1430, 470), (10, 1360, 1430, 1750)], "case_bigbench.pdf")


if __name__ == "__main__":
    R = main_runs()
    print({m: [level(r, k) for k in ("L1", "L5", "L2", "L4")] for m, r in R.items()})
    bars(R); dynamics(); tradeoff(R); tables(R)
    if len(sys.argv) > 1: cases(sys.argv[1])
