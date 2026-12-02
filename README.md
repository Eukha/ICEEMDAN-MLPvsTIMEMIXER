# EUA futures forecasting: code-only edition

This repository contains the research notebook for the undergraduate thesis
*A Comparative Performance Analysis of Hybrid ICEEMDAN–MLP and TimeMixer for
European Union Allowance Futures Price Forecasting*.

Eukharistia Yenadiputri · Undergraduate thesis in Actuarial Science ·
Institut Teknologi Sepuluh Nopember (ITS), 2026

## Notebook

[EUA_NOTEBOOK_FINAL.ipynb](notebooks/EUA_NOTEBOOK_FINAL.ipynb) contains the
data preparation, exploratory analysis, decomposition, model selection,
evaluation and forecasting code. Saved cell outputs have been removed.

For ICEEMDAN–MLP k-step validation, the training and validation series were
decomposed together. This creates validation leakage, so validation results
for that scenario should be interpreted with caution.

In the notebook's one-step testing strategy, the actual input is refreshed
once per forecast block; k-step testing recursively feeds back predictions.

## Data

The study uses daily closing prices, in EUR, for European Union Allowance
(EUA) futures from 2 January 2013 to 30 June 2026. The source is
[Investing.com historical data](https://www.investing.com/commodities/european-union-allowance-eua-year-futures-historical-data).
The original series contains 3,468 observations; linear interpolation on a
business-day calendar produces 3,520 observations.

The historical data are not included in this repository. For download and
file placement instructions, see the [dependency notes](docs/DEPENDENCIES.md#data-download-and-placement).
Access and redistribution are subject to the provider's terms.

## External code

Historical EUA prices, data-derived tables and figures, forecasts, trained
weights, caches, and external source code are not included. Obtain the input
data and the exact external code independently, subject to their applicable
permissions and licences. The [dependency and reproducibility notes](docs/DEPENDENCIES.md)
describe the expected paths and restrictions.

## Running the notebook

Install the packages in [requirements.txt](requirements.txt) using Python
3.11, and consult the [dependency and reproducibility notes](docs/DEPENDENCIES.md)
before starting Jupyter. A licensed MATLAB installation, a compatible MATLAB
Engine for Python, and the specific ICEEMDAN and TimeMixer code are required.
This repository does not provide the original full environment or the
checkpoints and therefore does not establish exact reproducibility.

**Do not select Run All merely to inspect the notebook.** Without matching
caches and checkpoints it can start computationally expensive decompositions
and grid searches, write or replace generated files, and regenerate historical
prices and other data-derived material. The ignore rules help avoid accidental
tracking, but do not grant redistribution rights or prevent manual upload.
Before publishing any generated material, independently check the applicable
data and code licences and remove restricted content.
