"""Rebuilds the clean portfolio figures for Sabrina Ni's coursework projects.

All numbers are the results reported in the original course notebooks
(PPHA 30545, Machine Learning for Public Policy, Fall 2026); raw course data
files are not redistributed here, so values are entered directly.
"""
import argparse
from pathlib import Path

import numpy as np
import matplotlib.pyplot as plt
from matplotlib.patches import Patch

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--output-dir", type=Path, default=Path(__file__).resolve().parents[1] / "figures")
args = parser.parse_args()
output_dir = args.output_dir.expanduser().resolve()
output_dir.mkdir(parents=True, exist_ok=True)

plt.rcParams.update({
    "font.family": "DejaVu Sans", "font.size": 11,
    "axes.spines.top": False, "axes.spines.right": False,
    "axes.edgecolor": "#444444", "axes.titleweight": "bold",
    "axes.titlesize": 13, "figure.dpi": 100, "savefig.dpi": 200,
})
INK, MUTED, ACCENT, ACCENT2 = "#2b2b2b", "#8a8a8a", "#b5483a", "#2f5d7c"

# ---------- Project 1: Flexible work and voting (SVM imputation) -----------
kernels = ["linear", "poly", "rbf", "sigmoid"]
Cs = [0.1, 1, 5, 10]
cv_err = np.array([           # rows = kernel, cols = C (5-fold CV error)
    [0.1386, 0.1378, 0.1382, 0.1384],
    [0.3680, 0.1644, 0.1482, 0.1480],
    [0.1766, 0.1590, 0.1550, 0.1536],
    [0.1398, 0.1708, 0.1788, 0.1834]])
fig, ax = plt.subplots(figsize=(7.2, 3.8))
im = ax.imshow(cv_err, cmap="YlOrRd", vmin=0.13, vmax=0.20, aspect="auto")
ax.set_xticks(range(4), [f"C = {c}" for c in Cs]); ax.set_yticks(range(4), kernels)
ax.xaxis.tick_top(); ax.tick_params(length=0)
for s in ax.spines.values(): s.set_visible(False)
for i in range(4):
    for j in range(4):
        v = cv_err[i, j]
        ax.text(j, i, f"{v:.3f}" if v < 0.3 else f"{v:.3f}*", ha="center", va="center",
                color="white" if v > 0.17 else INK, fontsize=11)
bi = np.unravel_index(cv_err.argmin(), cv_err.shape)
ax.add_patch(plt.Rectangle((bi[1]-.5, bi[0]-.5), 1, 1, fill=False, ec=ACCENT2, lw=3))
ax.set_title("Choosing the classifier: 5-fold CV error, 16 SVM models", loc="left", pad=28)
fig.text(0.01, 0.01, "Boxed = lowest error (linear kernel, C = 1, 13.8%). *poly at C = 0.1 hits 36.8%, off the colour scale.",
         fontsize=8.5, color=MUTED)
fig.tight_layout(rect=(0, 0.04, 1, 1)); fig.savefig(output_dir / "fig1a_svm_cv_heatmap.png"); plt.close()

# bias correction
raw, M = 0.3213, 0.7179
corr = raw / M
fig, ax = plt.subplots(figsize=(7.2, 3.6))
bars = ax.barh(["Corrected for\nmeasurement error", "Naive OLS on\nimputed work flexibility"],
               [corr, raw], color=[ACCENT2, MUTED], height=0.55)
for b, v in zip(bars, [corr, raw]):
    ax.text(v + 0.008, b.get_y() + b.get_height()/2, f"+{v*100:.1f} pts", va="center", fontweight="bold", color=INK)
ax.set_xlim(0, 0.56); ax.set_xlabel("Association with voting (percentage-point difference in probability)")
ax.xaxis.set_major_formatter(lambda x, _: f"{x*100:.0f}")
ax.set_title("Measurement-error adjustment changes the estimated association", loc="left")
ax.text(0.0, -0.33, "Scaling factor M(a, b) = 0.718, with a = 0.549 (share imputed flexible) and b = 0.138 (CV error).\n"
        "Controls: age, age squared, sex. Semi-synthetic CPS data; N = 5,000.",
        transform=ax.transAxes, fontsize=8.5, color=MUTED, va="top")
fig.tight_layout(); fig.savefig(output_dir / "fig1b_bias_correction.png", bbox_inches="tight"); plt.close()

# ---------- Project 2: returns to education coefficient plot --------------
labels = ["Education (per year)", "Married", "Hispanic", "White", "Black", "Veteran", "Children (per child)", "Female"]
est = [0.0912, 0.1806, -0.0153, 0.0313, -0.1308, -0.0393, -0.0084, -0.3632]
lo  = [0.085, 0.135, -0.078, -0.021, -0.215, -0.143, -0.029, -0.402]
hi  = [0.098, 0.226, 0.048, 0.084, -0.046, 0.064, 0.012, -0.324]
order = np.argsort(est)
fig, ax = plt.subplots(figsize=(7.2, 4.2))
for k, i in enumerate(order):
    sig = not (lo[i] <= 0 <= hi[i])
    col = ACCENT2 if sig else MUTED
    ax.plot([lo[i], hi[i]], [k, k], color=col, lw=2.2)
    ax.plot(est[i], k, "o", color=col, ms=7)
ax.axvline(0, color="#444", lw=0.8, ls="--")
ax.set_yticks(range(len(order)), [labels[i] for i in order])
ax.set_xlabel("Difference in log wage income (log points, roughly %)")
ax.set_title("What is associated with higher wages?", loc="left")
ax.legend(handles=[Patch(color=ACCENT2, label="95% CI excludes 0"), Patch(color=MUTED, label="95% CI includes 0")],
          frameon=False, loc="lower right", fontsize=9)
fig.text(0.01, 0.005, "OLS, 9,046 employed workers ages 14-70 (IPUMS ACS). Also controls for age and age squared. Adj. R2 = 0.30.",
         fontsize=8.5, color=MUTED)
fig.tight_layout(rect=(0, 0.03, 1, 1)); fig.savefig(output_dir / "fig2_wage_coefficients.png"); plt.close()

# ---------- Project 3: tax-evasion audit targeting -------------------------
models = ["Linear probability\n(cutoff 0.6)", "Linear probability\n(cutoff 0.5)", "KNN k=5\n(scaled)", "KNN k=1\n(5-fold CV pick)", "KNN k=5\n(unscaled)"]
errs = [11.08, 9.54, 5.15, 4.12, 3.61]
fig, ax = plt.subplots(figsize=(7.2, 3.9))
cols = [MUTED, MUTED, ACCENT2, ACCENT2, ACCENT]
b = ax.bar(models, errs, color=cols, width=0.6)
for r, v in zip(b, errs): ax.text(r.get_x()+r.get_width()/2, v+0.25, f"{v:.1f}%", ha="center", fontweight="bold")
ax.set_ylabel("Validation error rate (%)"); ax.set_ylim(0, 13)
ax.set_title("Predicting which audited firms evaded tax", loc="left")
ax.tick_params(axis="x", labelsize=8.5)
fig.text(0.01, 0.005, "Validation set of 388 firms. Caveat: all firms were already audited, so the model inherits that selection.",
         fontsize=8.5, color=MUTED)
fig.tight_layout(rect=(0, 0.03, 1, 1)); fig.savefig(output_dir / "fig3_audit_error_rates.png"); plt.close()


# ---------- Appendix: confusion-matrix heatmaps (tax-audit project) -------
cms = {
    "Linear probability, cutoff 0.5": [[221, 8], [29, 130]],
    "Linear probability, cutoff 0.6": [[225, 4], [39, 120]],
    "KNN k=5, unscaled": [[226, 3], [11, 148]],
    "KNN k=5, scaled": [[221, 8], [12, 147]],
}
fig, axes = plt.subplots(2, 2, figsize=(7.2, 6.4))
for ax, (name, cm) in zip(axes.ravel(), cms.items()):
    cm = np.array(cm)
    ax.imshow(cm, cmap="Blues", vmin=0, vmax=240)
    for i in range(2):
        for j in range(2):
            ax.text(j, i, cm[i, j], ha="center", va="center", fontsize=16, fontweight="bold",
                    color="white" if cm[i, j] > 120 else INK)
    ax.set_xticks([0, 1], ["No evasion", "Evasion"], fontsize=9)
    ax.set_yticks([0, 1], ["No evasion", "Evasion"], fontsize=9, rotation=90, va="center")
    ax.set_xlabel("Predicted", fontsize=9); ax.set_ylabel("Actual", fontsize=9)
    err = (cm[0, 1] + cm[1, 0]) / cm.sum() * 100
    ax.set_title(f"{name}\nerror {err:.1f}%", fontsize=10.5, loc="left")
    for s in ax.spines.values(): s.set_visible(False)
fig.suptitle("Confusion matrices, 388 validation firms", x=0.02, ha="left", fontweight="bold", fontsize=13)
fig.tight_layout(rect=(0, 0, 1, 0.95)); fig.savefig(output_dir / "fig5_confusion_matrices.png"); plt.close()

print(f"Saved five figures to {output_dir}")
