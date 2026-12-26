"""Reproduce the LinkedIn figures from the included Aspen sensitivity data."""
import csv
from pathlib import Path
import matplotlib
matplotlib.use("Agg")
import matplotlib.pyplot as plt
import numpy as np

ROOT = Path(__file__).resolve().parent
OUT = ROOT / "generated"
OUT.mkdir(exist_ok=True)
with (ROOT / "data/h2_whr_sensitivity_full.csv").open(newline="") as f:
    rows = list(csv.DictReader(f))
grid = [r for r in rows if int(r["case"]) <= 30 and r["status"] == "OK"]
reference = next(r for r in rows if int(r["case"]) == 31)
best = max(grid, key=lambda r: float(r["efficiency_percent"]))
groups = sorted({float(r["UA_W_K"]) for r in grid})
plt.rcParams.update({"font.family":"DejaVu Sans", "font.size":13,
    "text.color":"black", "axes.labelcolor":"black", "xtick.color":"black",
    "ytick.color":"black", "axes.spines.top":False, "axes.spines.right":False,
    "axes.titleweight":"bold", "savefig.facecolor":"white"})

def setup(title, subtitle):
    fig, ax = plt.subplots(figsize=(10, 7.5), dpi=180)
    fig.subplots_adjust(left=.14, right=.95, top=.79, bottom=.18)
    fig.text(.10,.945,title,fontsize=23,weight="bold",va="top")
    fig.text(.10,.885,subtitle,fontsize=12,va="top")
    fig.text(.10,.065,"Aspen Plus V14  |  Pure H₂ working fluid, not fuel  |  Simulation, not plant validation",fontsize=10)
    ax.grid(color=".88", linewidth=.8)
    ax.set_axisbelow(True)
    return fig, ax

fig, ax = setup("Pressure loss reduces cycle efficiency",
                "30 converged grid cases · Effect of recuperator conductance and cold-side pressure loss")
markers = ["o","s","^","D","v","P"]
styles = ["-","--","-.",":","--","-"]
colors = ["#2459A6", "#D47D18", "#15876E", "#9856A0", "#BF483E", "#007F9B"]
for ua, m, ls, color in zip(groups, markers, styles, colors):
    g=sorted([r for r in grid if float(r["UA_W_K"]) == ua],
             key=lambda r:float(r["cold_pressure_loss_bar"]))
    ax.plot([float(r["cold_pressure_loss_bar"]) for r in g],
            [float(r["efficiency_percent"]) for r in g], marker=m, linestyle=ls,
            color=color, linewidth=1.7, markersize=6, label=f"{ua:.2f} W/K")
ax.set(xlabel="Cold-side recuperator pressure loss (bar)",ylabel="Net thermal efficiency (%)",
       xticks=[0,.25,.5,.75,1], xlim=(-.035,1.035), ylim=(-15,28))
ax.axhline(0,color=".45",linestyle="--",linewidth=1)
ax.legend(title="Recuperator UA", ncol=2, loc="lower left", fontsize=9, title_fontsize=10, frameon=True)
fig.savefig(OUT/"01_efficiency_tradeoff.png")
plt.close(fig)

fig, ax = setup("Pressure loss erodes net shaft power",
                "Same net-power curve for all six tested recuperator conductances")
g=sorted([r for r in grid if float(r["UA_W_K"]) == groups[0]],
         key=lambda r:float(r["cold_pressure_loss_bar"]))
x=np.array([float(r["cold_pressure_loss_bar"]) for r in g])
y=np.array([float(r["net_power_kW"]) for r in g])
cross=x[3]-y[3]*(x[4]-x[3])/(y[4]-y[3])
ax.plot(x,y,"o-",color="#2459A6",linewidth=2.4,markersize=7)
ax.scatter([x[-1]],[y[-1]],color="#BF483E",zorder=5,s=65)
ax.axhline(0,color=".45",linestyle="--",linewidth=1)
ax.scatter([cross],[0],facecolors="white",edgecolors="#D47D18",linewidths=2,zorder=6,s=85)
ax.annotate(f"Approx. break-even: {cross:.2f} bar\n(linear interpolation)",
            (cross,0),xytext=(.43,-.077),arrowprops={"arrowstyle":"->","color":"black"},fontsize=11)
ax.annotate(f"{y[0]:.3f} kW",(x[0],y[0]),xytext=(.11,.255),fontsize=12)
ax.set(xlabel="Cold-side recuperator pressure loss (bar)",ylabel="Net shaft power (kW)",
       xticks=x,xlim=(-.04,1.04),ylim=(-.14,.32))
fig.savefig(OUT/"02_net_power_vs_pressure_loss.png")
fig.savefig(OUT/"figure_03_net_power_vs_pressure_loss.pdf")
plt.close(fig)

fig, ax = setup("Higher conductance improves efficiency",
    "Zero cold-side pressure loss · Reference and highest-efficiency tested grid point")
vals=[float(reference["efficiency_percent"]),float(best["efficiency_percent"])]
labels=[f"Reference\nUA = {float(reference['UA_W_K']):.2f} W/K",
        f"Best tested case\nUA = {float(best['UA_W_K']):.2f} W/K"]
bars=ax.bar(labels,vals,color=["#4878CF","#16A68D"],edgecolor="#243645",width=.52)
ax.bar_label(bars,labels=[f"{v:.2f}%" for v in vals],padding=6,fontsize=17,fontweight="bold")
ax.set(ylabel="Net thermal efficiency (%)",ylim=(0,30))
ax.text(.5, .03, f"Both cases: {float(best['net_power_kW']):.3f} kW net shaft power",
        transform=ax.transAxes, ha="center",fontsize=12,
        bbox={"facecolor":"white","edgecolor":"none","pad":5})
fig.savefig(OUT/"03_reference_vs_best_case.png")
plt.close(fig)

# Compact vector chart for the technical report (same size as the original).
fig, ax = plt.subplots(figsize=(444/72,185/72))
fig.subplots_adjust(left=.115,right=.97,bottom=.22,top=.95)
ax.spines["top"].set_visible(True)
ax.spines["right"].set_visible(True)
for ua, m, ls, color in zip(groups, markers, styles, colors):
    g=sorted([r for r in grid if float(r["UA_W_K"]) == ua],
             key=lambda r:float(r["cold_pressure_loss_bar"]))
    ax.plot([float(r["cold_pressure_loss_bar"]) for r in g],
            [float(r["efficiency_percent"]) for r in g], marker=m, linestyle=ls,
            color=color, linewidth=1.25, markersize=3.5, label=f"{ua:.2f} W/K")
ax.set_xticks([0,.25,.5,.75,1], labels=["0","0.25","0.5","0.75","1"])
ax.set_xlim(-.025,1.025)
ax.set_ylim(-15,27)
ax.set_xlabel("Cold-side recuperator pressure loss (bar)", fontsize=9.5)
ax.set_ylabel("Net thermal efficiency (%)", fontsize=9.5)
ax.tick_params(labelsize=9)
ax.grid(color=".88", linewidth=.6)
ax.set_axisbelow(True)
ax.axhline(0,color=".45",linestyle="--",linewidth=.7)
ax.legend(ncol=2,loc="lower left",fontsize=7.6,frameon=True,framealpha=.95,
          handlelength=2.2,columnspacing=.8,borderpad=.35,labelspacing=.25)
fig.savefig(OUT/"figure_02_efficiency_vs_pressure_loss.pdf")
plt.close(fig)
