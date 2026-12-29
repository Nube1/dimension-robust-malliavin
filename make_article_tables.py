"""Select the table rows printed in the article from the full result tables.

Reads results/bench_[A-F].tex and results/public_portfolio.tex, which hold the
full tables of Supplement 4, and writes the shorter tables of the article.
No re-estimation.
"""
from pathlib import Path

RESULTS = Path(__file__).resolve().parent / "results"


def rows(name):
    text = (RESULTS / f"{name}.tex").read_text()
    return [line for line in text.splitlines() if "&" in line]


def select(name, keep, label):
    """Columns: setting, estimator, truth, mean, RMSE, coverage."""
    out = []
    for line in rows(name):
        c = [x.strip() for x in line.replace("\\\\", "").split("&")]
        if keep(c):
            out.append(" & ".join([label(c), c[1], *c[2:5], c[6]]) + r" \\")
    return out


def bench_selected():
    kappa = {"10": "10", "10000": "10^4"}
    case_a = ("location score", "uniform chord*", "aligned jitter 0.3")
    groups = [
        select("bench_A", lambda c: c[0] in ("2", "100") and c[1] in case_a,
               lambda c: f"A, $D={c[0]}$"),
        select("bench_B", lambda c: c[0] in ("8/1", "8/2", "8/8"),
               lambda c: "B, $r=8$"),
        select("bench_C", lambda c: c[0] in kappa,
               lambda c: rf"C, $\kappa={kappa[c[0]]}$"),
        select("bench_D", lambda c: c[0] in ("3", "3000"),
               lambda c: f"D, $M={c[0]}$"),
        select("bench_E", lambda c: True, lambda c: "E")
        + select("bench_F", lambda c: True, lambda c: "F"),
    ]
    return "\n\\midrule\n".join("\n".join(g) for g in groups)


def portfolio_selected():
    lines = rows("public_portfolio")
    groups = [[x for x in lines if x.startswith(f"{d} ")] for d in (5, 49)]
    return "\n\\midrule\n".join("\n".join(g) for g in groups)


if __name__ == "__main__":
    for name, body in (("bench_selected", bench_selected()),
                       ("public_portfolio_selected", portfolio_selected())):
        (RESULTS / f"{name}.tex").write_text(body + "\n\\bottomrule\n")
