"""Render the executed CSV outputs into manuscript tables. No re-estimation."""
from pathlib import Path
import pandas as pd
import json
root=Path(__file__).resolve().parent
d=pd.read_csv(root/"results/public_portfolio.csv")
di=pd.read_csv(root/"results/public_portfolio_diagnostics.csv")
q=pd.read_csv(root/"results/public_quadratic.csv")
lines=[]
for _,r in di.iterrows():
    lines.append(f"{int(r.d)} & {r.train_K_pp:.3f} & {r.slope_pp:.3f} & {100*r.gaussian_breach:.2f} & {int(r.test_breaches)} & {100*r.test_breach:.2f} & {r.reference_derivative:.5f} & {r.reference_se:.5f}"+r" \\")
(root/"results/public_diagnostics.tex").write_text("\n".join(lines)+"\n"+r"\bottomrule"+"\n")
lines=[]
for _,r in d.iterrows():
    lines.append(f"{int(r.d)} & {r.method} & {r.estimate:.5f} & {r.rmse_to_reference:.5f} & {r.mean_per_draw_variance:.5f} & {r.mean_replicate_ms:.2f}"+r" \\")
(root/"results/public_portfolio.tex").write_text("\n".join(lines)+"\n"+r"\bottomrule"+"\n")
lines=[]
for _,r in q.iterrows():
    lines.append(f"{r.method} & {r.estimate:.5f} & {r.rmse_to_reference:.5f} & {r.mean_per_draw_variance:.5f} & {r.mean_replicate_ms:.2f}"+r" \\")
(root/"results/public_quadratic.tex").write_text("\n".join(lines)+"\n"+r"\bottomrule"+"\n")
