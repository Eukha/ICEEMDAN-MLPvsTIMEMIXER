# EUA futures forecasting: MATLAB-only publication variant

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

## Source Code

The [TimeMixer files used by the notebook](source/TimeMixer-main/) are included
unchanged from the research copy. Their upstream source and license notices are
listed in [THIRD_PARTY_NOTICES.md](THIRD_PARTY_NOTICES.md).

This separate publication variant includes a new [MATLAB-only adapter](source/iceemdan_ref_kode/iceemdan_backend.py)
that calls the original MATLAB implementation without including its algorithm
or requiring the research Python port. The two MATLAB files are not bundled;
the [setup guide](docs/DEPENDENCIES.md#iceemdan-files-and-verification) gives
their original download locations, placement instructions and exact hashes.
See the [synthetic validation report](docs/MATLAB_WRAPPER_VALIDATION.md) for
the scope and limits of the adapter comparison.

## Running the notebook

Install the packages in [requirements.txt](requirements.txt) using Python
3.11, and follow the [installation and execution guide](docs/DEPENDENCIES.md)
before starting Jupyter. A licensed MATLAB installation, a compatible MATLAB
Engine for Python, the external ICEEMDAN files, and authorized data are
required. This repository does not provide the original full environment,
data, caches, or checkpoints and therefore does not establish exact
reproducibility. Use a clean project root: the new adapter has a different
fingerprint, so the study's ICEEMDAN–MLP caches and checkpoints are not
directly compatible. Do not modify integrity checks to reuse them.

**Do not select Run All merely to inspect the notebook.** Without matching
caches and checkpoints it can start computationally expensive decompositions
and grid searches, write or replace generated files, and regenerate historical
prices and other data-derived material. The ignore rules help avoid accidental
tracking, but do not grant redistribution rights or prevent manual upload.
Before publishing any generated material, independently check the applicable
data and code licences and remove restricted content.

## References

- Colominas, M. A., Schlotthauer, G., and Torres, M. E. (2014). Improved
  complete ensemble EMD: A suitable tool for biomedical signal processing.
  *Biomedical Signal Processing and Control, 14*, 19–29.
  [doi:10.1016/j.bspc.2014.06.009](https://doi.org/10.1016/j.bspc.2014.06.009).
- Torres, M. E., Colominas, M. A., Schlotthauer, G., and Flandrin, P. (2011).
  A complete ensemble empirical mode decomposition with adaptive noise.
  *IEEE ICASSP*. [doi:10.1109/ICASSP.2011.5947265](https://doi.org/10.1109/ICASSP.2011.5947265).
- Rilling, G., Flandrin, P., and Gonçalves, P. (2003). On empirical mode
  decomposition and its algorithms. *IEEE-EURASIP NSIP*.
  [Author's EMD resources](https://perso.ens-lyon.fr/patrick.flandrin/emd.html).
- Svozil, D., Kvasnička, V., and Pospíchal, J. (1997). Introduction to
  multi-layer feed-forward neural networks. *Chemometrics and Intelligent
  Laboratory Systems, 39*(1), 43–62.
  [doi:10.1016/S0169-7439(97)00061-0](https://doi.org/10.1016/S0169-7439%2897%2900061-0).
- Wang, S., et al. (2024). TimeMixer: Decomposable multiscale mixing for
  time series forecasting. *ICLR*. [Paper](https://openreview.net/forum?id=7oLshfEIC2).
- Kim, T., et al. (2022). Reversible instance normalization for accurate
  time-series forecasting against distribution shift. *ICLR*.
  [Paper](https://openreview.net/forum?id=cGDAkQo1C0p).
