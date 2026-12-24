# Sabrina Ni | Public Policy Research & Visual Communication

Graduate coursework on voting participation, economic inequality, and policy decision-making, presented through concise analysis and data visualization.

**University of Chicago Harris School of Public Policy, MPP expected June 2027**  
University College London, BA Philosophy, First Class Honours  
Contact: niy@uchicago.edu

## Start here: work schedules and voting participation

**Question:** How can researchers study the relationship between work flexibility and voting when the two measures come from separate surveys?

For a Machine Learning for Public Policy course project, I used semi-synthetic teaching versions of two Current Population Survey supplements. I trained a support vector machine on work-schedule data, selected its settings using five-fold cross-validation, and imputed work flexibility for 5,000 observations in the voting data.

The reported results show a roughly **32 percentage-point association** between predicted work flexibility and voting, increasing to approximately **45 points** under the project's measurement-error adjustment. The selected classifier's cross-validation error was **13.8%**.

**Interpretation matters:** These estimates describe an association in teaching data. They do not establish that flexible work causes voting or that an Election Day holiday would raise turnout by these amounts. The adjustment depends on its assumptions, and demographic predictors may themselves be associated with voting.

![Cross-validation error across SVM settings](figures/fig1a_svm_cv_heatmap.png)

![Unadjusted and measurement-error-adjusted voting associations](figures/fig1b_bias_correction.png)

This project illustrates integrating information across sources, checking model performance, communicating findings, and explaining limits relevant to policy interpretation.

## Additional projects

| Project | Research and communication focus | Read more |
| --- | --- | --- |
| Education and wage income | Summarizing regression estimates, uncertainty, and limits of observational evidence | [Analysis and figures](FULL_PORTFOLIO.md#2-returns-to-education-and-the-wage-gap) |
| Tax-audit targeting | Comparing false positives and false negatives; explaining selection bias in administrative data | [Analysis and figures](FULL_PORTFOLIO.md#3-targeting-tax-audits) |
| Art and design | Visual storytelling, spatial reasoning, and communicating complex ideas | [Selected work](FULL_PORTFOLIO.md#part-iii-art-and-design) |

[Browse the complete portfolio](FULL_PORTFOLIO.md) · [View the original seven-page PDF](portfolio.pdf)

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
README.md                 Research overview and featured voting project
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
