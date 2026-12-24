# Sabrina Ni | Public Policy Research & Visual Communication

A portfolio of data visualization, policy analysis, and art: communicating evidence through charts, clear interpretation, and visual storytelling.

**University of Chicago Harris School of Public Policy, MPP expected June 2027**  
University College London, BA Philosophy, First Class Honours  
Contact: niy@uchicago.edu

## Selected data visualizations

These examples show different ways to communicate policy-relevant evidence: a coefficient plot for estimates and uncertainty, a bar chart for model comparisons, and heatmaps for error patterns. The projects come from PPHA 30545, Machine Learning for Public Policy (Fall 2026).

### Estimates and uncertainty: education and wage income

![Regression estimates and confidence intervals for wage income](figures/fig2_wage_coefficients.png)

**Communication focus:** A common horizontal scale supports comparison across estimates; intervals show uncertainty and a zero reference line anchors interpretation. These are conditional associations, not causal effects.

[Read the question, methods, findings, and limitations](FULL_PORTFOLIO.md#2-returns-to-education-and-the-wage-gap)

### Comparing performance: tax-audit targeting

![Validation error rates across tax-audit classifiers](figures/fig3_audit_error_rates.png)

**Communication focus:** Direct percentage labels make the model comparison easy to scan. Error rates need context: the sample contains firms already selected for audits, so the results may not generalize to other firms.

![False-positive and false-negative counts across four classifiers](figures/fig5_confusion_matrices.png)

**Communication focus:** Consistent panel scales and explicit actual/predicted axes let readers inspect the errors behind a headline accuracy measure. The panels show why false positives and false negatives deserve separate attention.

[Read the analysis and selection-bias caveat](FULL_PORTFOLIO.md#3-targeting-tax-audits)

### Communicating a policy association: work schedules and voting

![Cross-validation error across SVM settings](figures/fig1a_svm_cv_heatmap.png)

For this course project, I used semi-synthetic teaching versions of two Current Population Survey supplements. A support vector machine predicted work flexibility, which was then imputed for 5,000 observations in the voting data. The selected classifier's cross-validation error was 13.8%.

The reported association between predicted work flexibility and voting was approximately 32 percentage points, or about 45 points under the coursework's measurement-error adjustment. This is an association in teaching data; it does not establish the effect of flexible work or an Election Day holiday on turnout.

[Read the complete project](FULL_PORTFOLIO.md#1-is-flexible-work-associated-with-voting)

## Art, composition, and visual storytelling

Selected work from my 2018–2021 art portfolio includes drawing, painting, architectural models, CAD, Photoshop, and Illustrator. These pieces complement the data projects with examples of composition, spatial reasoning, and visual narrative.

<p>
<img src="art/plate_p03.jpg" width="48%" alt="The Other Side of Cities: urban design and social interaction">
<img src="art/plate_p08.jpg" width="48%" alt="Spatial studies and models interpreting a painting">
</p>

[Browse selected art and design](FULL_PORTFOLIO.md#part-iii-art-and-design) · [Open the complete art portfolio](art/Sabrina_Ni_Art_Portfolio_full.pdf)

## Complete portfolio

[Browse all projects, figures, and artwork](FULL_PORTFOLIO.md) · [View the original seven-page PDF](portfolio.pdf)

## Code and evidence

The included Python script **redraws five figures from numerical results already reported in the coursework**. It does not fit the models or reproduce the underlying analyses. The original notebooks, raw datasets, and assignment materials are not included in this ZIP.

Some additional images were supplied as exports from the original notebooks and cannot be regenerated with this script. Findings are reported from the supplied portfolio; they have not been independently replicated against the original data.

Data sources identified in the supplied materials:

- Current Population Survey supplements, semi-synthetic teaching versions.
- IPUMS USA American Community Survey extract.
- An India tax-audit dataset supplied for coursework.

### Redraw the five supported figures

From the repository root (verified with Python 3.12):

```bash
python -m venv .venv
source .venv/bin/activate
python -m pip install -r requirements.txt
python code/make_figures.py
```

To write previews to another folder:

```bash
python code/make_figures.py --output-dir /tmp/portfolio-figures
```

## Repository guide

```text
README.md                 Selected data visualizations and design work
FULL_PORTFOLIO.md         Complete data, visualization, and art portfolio
portfolio.pdf             Supplied original PDF, retained unchanged
code/make_figures.py      Redraws five figures from reported results
figures/                  Supplied and redrawn charts
art/                      Selected artwork and the complete art portfolio
requirements.txt          Python plotting dependencies
```

**Editorial correction:** The original PDF describes the linear probability model at a 0.6 cutoff as having the fewest false alarms. The supplied matrices show 4 false alarms for that model and 3 for unscaled KNN. The web narrative corrects this comparison; the original PDF remains unchanged.

Coursework: PPHA 30545, Machine Learning for Public Policy, Fall 2026. This is an independent student portfolio and does not imply affiliation with any prospective employer.

All artwork and writing © Sabrina Ni. No open-source license is granted by this repository.
