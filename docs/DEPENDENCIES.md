# Dependencies and reproducibility

The notebook expects the project root to contain the paths below. Set
`EUA_PROJECT_ROOT` if the current working directory is not the project root or
its `notebooks` directory.

- `data/raw/harga_eua_futures_2013_2026.csv`: independently acquired and
  authorized historical input, with the expected `Date` and `Price` columns.
  The notebook checks specific dataset sizes, dates and splits, so another
  download or revision may not satisfy its assertions.
- `source/iceemdan_ref_kode/iceemdan_backend.py` and its matching reference
  implementation, including `colominas_matlab_reference/iceemdan.m` and
  `colominas_matlab_reference/emd.m`. The original backend bundle is not
  supplied, and its distribution rights have not been established. The
  notebook checks the MD5 of `iceemdan.m` and fingerprints the backend.
- `source/TimeMixer-main/`: the exact TimeMixer source used by the study. The
  notebook checks SHA-256 hashes for five files. An arbitrary upstream revision
  need not match, and the precise upstream revision has not been established.
  [TimeMixer upstream](https://github.com/kwuking/TimeMixer) is a starting
  point; check the licences of every file actually obtained and used.
- A licensed MATLAB release and its matching
  [MATLAB Engine for Python](https://www.mathworks.com/help/matlab/matlab_external/install-the-matlab-engine-for-python.html).
  MATLAB and the Engine are not bundled. Python package ranges are a baseline,
  not a lockfile; the complete original environment was not recorded.

The original dataset was sourced from Investing.com. Its redistribution and
the redistribution of derived material require independent permission review;
consult the [Investing.com terms](https://cdn.investing.com/about-us/terms_and_conditions.pdf).
Nothing in this repository grants rights to that data or third-party code.

## Data download and placement

1. Visit the [EUA futures historical data page](https://www.investing.com/commodities/european-union-allowance-eua-year-futures-historical-data)
   and select daily data from 2 January 2013 through 30 June 2026. Sign in or
   satisfy any other access requirements if needed; download availability and
   access are governed by the provider's terms.
2. Download the available historical-data CSV for personal use where permitted.
   Save or rename it as `data/raw/harga_eua_futures_2013_2026.csv` relative
   to the project root, creating the `data/raw` directories if necessary. If
   `EUA_PROJECT_ROOT` is set, use that directory as the project root.
3. Check the CSV locally: it must be comma-delimited with columns named exactly
   `Date` and `Price`. Dates must use `MM/DD/YYYY`; prices must be numeric
   with a decimal point, not a decimal comma. The notebook strips commas as
   thousands separators. Additional columns are allowed. The data must have
   no missing prices, duplicate dates, or weekend observations.

The research dataset contains 3,468 original daily closing-price observations
in EUR and 3,520 business-day observations after linear interpolation. A
current download may differ in coverage, formatting, or revised values and may
fail the notebook's assertions. Changing the CSV also changes its SHA-256,
which is used to identify runs and caches, so exact reproduction is not
guaranteed. Keep the input and any generated outputs local unless you have
the necessary redistribution rights; do not commit or upload the CSV.

The original selected checkpoints, scalers, caches and all research results
are excluded. Consequently the saved research results cannot be reproduced
directly from this package. A complete run may perform ICEEMDAN decomposition
and up to 36 one-step MLP, 36 k-step MLP and 192 TimeMixer grid-search trials,
depending on which matching artifacts exist. It can generate restricted actual
prices, transformed data, predictions and figures under `results/` and
`artifacts/`. Never publish these outputs without checking the applicable
permissions. Notebook cells may also display such data in newly saved outputs.

Load checkpoints only from trusted sources: the notebook uses PyTorch loading
with `weights_only=False`, which can execute code when the file is malicious.
