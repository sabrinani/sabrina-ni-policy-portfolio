# Sabrina Ni: Portfolio of Data Analysis, Visualization & Art

<p>Master of Public Policy, University of Chicago Harris (June 2027) &nbsp;|&nbsp; BA Philosophy, University College London (First Class Honours)<br>niy@uchicago.edu</p>

**[Download the original PDF](portfolio.pdf)**

The PDF is the supplied original. The web text corrects its false-alarm comparison: unscaled KNN has 3 false alarms; the linear probability model at a 0.6 cutoff has 4.

I work where quantitative social science meets visual communication. This portfolio pairs three data projects from my graduate coursework, built in Python, with selected art and design work, to show how I move from a question to evidence to a picture a reader can understand quickly.

**Contents.** Part I: Data projects (flexible work and voting; returns to education and wages; targeting tax audits). Part II: Confusion matrices and larger graphs. Part III: Art and design (selected works, 2018 to 2021).

## Part I. Data Projects

*Coursework from PPHA 30545, Machine Learning for Public Policy (Fall 2026). Most figures were redrawn for this portfolio from the results reported in the original analyses; the wage-by-degree scatterplot and the ROC curve come directly from the original notebooks.*

### 1. Is flexible work associated with voting?

**Question.** Would making Election Day a holiday help people who cannot take time off to vote? The two surveys available (CPS Voting Supplement and CPS Work Schedules Supplement, semi-synthetic teaching versions) cover different people, so no one has both a voting record and a work schedule.

**Approach.** I trained a support vector machine on the work-schedule survey to predict who has a flexible schedule from demographics, tuned it with 5-fold cross-validation over 16 kernel and cost combinations, imputed flexibility for the 5,000 people in the voting survey, and regressed voting on the imputed measure with controls for age and sex. Because imputation is noisy, I then corrected the coefficient for measurement error.

**Finding.** A linear SVM (C = 1) performed best, misclassifying 13.8% of people in cross-validation. People predicted to have flexible schedules were about 32 percentage points more likely to vote. After correcting for the measurement error in the imputed variable, the estimate rises to about 45 points, so the naive estimate understates the association.

**Caveat.** This is an association in semi-synthetic data, and the imputed variable is built from the same demographics that predict voting, so it should not be read as the causal effect of a holiday.

<div class="figrow">
<img src="figures/fig1a_svm_cv_heatmap.png" width="48%">
<img src="figures/fig1b_bias_correction.png" width="48%">
</div>

*Skills shown:* data integration across surveys, one-hot encoding and feature scaling, hyperparameter tuning, measurement-error correction, honest interpretation.

### 2. Returns to education and the wage gap

**Question.** How much do wages rise with schooling, and how do wages differ by sex, race and marital status once other factors are held constant?

**Approach.** I pulled a 10,000-household extract of the American Community Survey (IPUMS USA), cleaned it, and kept 9,046 employed workers aged 14 to 70 with positive wage income. I modelled log wage income on education, a quadratic in age, demographic controls and degree indicators, then tested whether the return to schooling differs by degree ("sheepskin" effects).

**Findings.**

- Each additional year of education is associated with roughly 9% higher wage income (coefficient 0.091), holding the other variables fixed.
- Women's wage income is about 30% lower than men's with the same measured characteristics (coefficient -0.363).
- The education slope is not constant: in the degree model it is slightly negative below a high-school diploma and about 7 to 8% per year above it, and adjusted R-squared rises from 0.30 to 0.32.

**Caveat.** These are conditional correlations. Selection into schooling and unmeasured factors mean they are not causal estimates, and the gaps by sex and race describe patterns in the data rather than their causes.

<div class="figrow">
<img src="figures/fig2_wage_coefficients.png" width="47%">
<img src="figures/fig2b_wage_by_diploma.png" width="47%">
</div>

*Skills shown:* extracting and cleaning public microdata, regression with interactions and splines, visualizing uncertainty with confidence intervals, separating association from causation.

### 3. Targeting tax audits

**Question.** Can an audit agency pick out firms likely to be evading tax, so audits are spent where they recover revenue? The data are firms in India that were suspected of evasion and then audited.

**Approach.** I compared a linear probability model (at two decision thresholds) with k-nearest neighbors, with and without scaling the predictors, and chose k by 5-fold cross-validation. I judged models by error rate, the share of flagged firms that really evaded, and the ROC curve.

**Findings.** The linear probability model misclassified 9.5% of validation firms at a 0.5 cutoff (AUC 0.98). KNN with k = 5 and unscaled predictors did best at 3.6%, with 98% of flagged firms confirmed as evaders. Scaling made it worse (5.2%), probably because the money-value variables that carry the most signal were down-weighted.

**Caveat.** Every firm in the data had already been audited. A model trained on them will favour firms that resemble past audit targets and may miss evaders that look different, so using it heavily could entrench its own blind spots.

<div class="figrow">
<img src="figures/fig3_audit_error_rates.png" width="52%">
<img src="figures/fig3b_roc_curve.png" width="40%">
</div>

*Skills shown:* classification metrics and trade-offs between false positives and false negatives, model comparison, thinking about selection bias in policy applications.

## Part II. Matrices and Larger Graphs

*More visual output from the same coursework (PPHA 30545). The confusion matrices were redrawn from the reported results; the other figures come directly from the original notebooks.*

### Confusion matrices for the tax-audit models

Each panel shows how one model's predictions compare with what the audits actually found among 388 validation firms. KNN with k = 5 (unscaled) catches 148 of the 159 firms that evaded tax and raises only 3 false alarms. The linear probability model at a 0.6 cutoff raises fewer false alarms than its 0.5-cutoff version (4 versus 8), but misses 39 evaders, which is the trade-off an audit agency has to weigh against the cost of each audit.

<div class="figrow">
<img src="figures/fig5_confusion_matrices.png" width="62%">
</div>

### Exploring which features predict gas mileage

Scatterplots and boxplots of vehicle characteristics against high or low gas mileage (the Auto data set), used to decide which predictors to carry into classification models.

<div class="figrow">
<img src="figures/appx_eda_grid.png" width="98%">
</div>

### Choosing model complexity with cross-validation

Top: cross-validated error against the number of components for principal components regression and partial least squares, predicting college applications (College data). Bottom: cross-validated error for a classification tree (OJ data) as the cost-complexity penalty and the tree size change.

<div class="figrow">
<img src="figures/appx_pcr_cv.png" width="48%">
<img src="figures/appx_pls_cv.png" width="48%">
</div>
<div class="figrow">
<img src="figures/appx_pruning_alpha.png" width="48%">
<img src="figures/appx_pruning_size.png" width="48%">
</div>

### Trees and a test-set confusion matrix

A depth-3 tree and the cross-validated pruned tree (OJ data), alongside the confusion matrix for the unpruned tree on the test set, where 76 of 321 cases were misclassified.

<div class="figrow">
<img src="figures/appx_tree_depth3.png" width="36%">
<img src="figures/appx_pruned_tree.png" width="30%">
<img src="figures/appx_oj_confusion.png" width="27%">
</div>

## Part III. Art and Design

*Selected works from "Sabrina's Wonderland," my portfolio of work from 2018 to 2021. Media include pencil, charcoal, watercolor, oil, models, CAD, Photoshop and Illustrator.*

Before turning to social science, I spent several years making drawings, paintings and architectural models. The thread between the two is that I like to make a system visible: a network of social ties, the layers of space inside a painting, the phases of growing up. Some of these projects begin with a research question and end in a drawing that argues for an answer.

### The Other Side of Cities: urban development and social interaction

I asked why people in ever larger cities seem more isolated, and designed a new social network for a city section. I used the "six degrees of separation" principle to map connections between people, then developed hand-drawn scenes organized around ideas such as trust, connection and healing. *(CAD, Photoshop, Illustrator, hand drawing.)*

<div class="figrow">
<img src="art/plate_p03.jpg" width="44%">
<img src="art/plate_p05.jpg" width="44%">
</div>

### Inspiration Box and Transform: reading a painting as space

I broke a Rubens triptych into layers of space, drew each layer as a 2.5D study, and built models in which the layers become rooms and stairs that can rotate around a central base. *(Pencil sketch, models.)*

<div class="figrow">
<img src="art/plate_p08.jpg" width="44%">
<img src="art/plate_p10.jpg" width="44%">
</div>

### #HUMAN: five phases of growing up

An oil painting and a wire mask made from a single iron wire, reflecting on my first 17 years and how experiences shaped my attitude toward the future. The painting moves through five phases, from craving attention through hurt to learning to live with memories. *(Oil painting, wire, model-making, Photoshop.)*

<div class="figrow">
<img src="art/plate_p17.jpg" width="44%">
<img src="art/plate_p18.jpg" width="44%">
</div>

### Holding on to the Best Part of My Childhood: doors and thresholds

Studying arched doorways from Roman aqueducts and Hadrian's Villa, I designed a series of door typologies that move from public to private space, with digital drawings of the courtyard, film room and stair-seats they create. *(Models, pencil sketch, digital drawing.)*

### Boundaries and figure studies

"Touch But Not Touching" is a cement-and-clay sculpture about a friendship that drifted apart; I then deconstructed it so that only the most memorable pieces remained, coloured to match emotions. The last plate shows timed figure drawings. *(Wire, clay, cement, glass; charcoal, watercolor and pen.)*

<div class="figrow">
<img src="art/plate_p14.jpg" width="32%">
<img src="art/plate_p20.jpg" width="32%">
<img src="art/plate_p21.jpg" width="32%">
</div>

**[Open the complete 21-page art portfolio (PDF)](art/Sabrina_Ni_Art_Portfolio_full.pdf)**





---

## About this repository

```
portfolio/
├── README.md            project overview
├── FULL_PORTFOLIO.md    complete portfolio narrative
├── portfolio.pdf        print version of this portfolio
├── figures/             data figures used above
├── art/
│   ├── Sabrina_Ni_Art_Portfolio_full.pdf   complete 21-page art portfolio
│   └── plate_*.jpg      selected pages shown above (web-sized)
├── code/
│   └── make_figures.py  redraws the new figures (matplotlib)
└── requirements.txt
```

**Reproducing the figures.** From the repository root, run `python -m pip install -r requirements.txt` and then `python code/make_figures.py`. The script uses the results reported in the original analyses; the underlying course datasets are not redistributed here.

**Data sources.** Current Population Survey supplements (semi-synthetic teaching versions), IPUMS USA American Community Survey extract, and a Comptroller and Auditor General of India audit dataset supplied for coursework.

All artwork and writing © Sabrina Ni.
