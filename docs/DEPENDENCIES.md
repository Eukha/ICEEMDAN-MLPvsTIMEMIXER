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
