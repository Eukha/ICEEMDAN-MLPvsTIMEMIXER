# Dependencies and reproducibility

The notebook expects the project root to contain `notebooks/`, `data/raw/`,
`source/iceemdan_ref_kode/`, and `source/TimeMixer-main/`. Set
`EUA_PROJECT_ROOT` to the project root if starting Jupyter elsewhere. The five
TimeMixer files needed by this notebook and a new MATLAB-only Python adapter
are included; the data, MATLAB, MATLAB Engine, and the two external MATLAB
algorithm files are not. The research Python port is not needed by this
variant. See
[third-party notices](../THIRD_PARTY_NOTICES.md) for provenance and licenses.

**Current limitation:** use the exact MATLAB files described below and an
authorized dataset. The new adapter has a distinct fingerprint: the study's
ICEEMDAN–MLP caches and checkpoints are not directly compatible. Do not
substitute another algorithm or bypass integrity checks. The separate
[validation report](MATLAB_WRAPPER_VALIDATION.md) describes the synthetic
comparison; it is not a full notebook reproduction.

## Python and MATLAB setup

The notebook records Python 3.11.9. The package ranges in
[requirements.txt](../requirements.txt) are a compatibility baseline, not a
tested lockfile; exact package versions and the original MATLAB release are
not fully established. JupyterLab, ipykernel, IPython, NumPy, pandas,
Matplotlib, SciPy, statsmodels and PyTorch are needed by the notebook and its
dependencies. The new adapter does not import the Python port.

From the project root on Windows, for example:

```powershell
py -3.11 -m venv .venv
.\.venv\Scripts\python.exe -m pip install -r requirements.txt
.\.venv\Scripts\python.exe -m ipykernel install --user --name eua-research --display-name "Python (EUA research)"
```

If the Windows `py` launcher is unavailable, use a Python 3.11 executable to
run `python -m venv .venv` instead.

Install a licensed MATLAB release compatible with Python 3.11, and install its
matching [MATLAB Engine for Python](https://www.mathworks.com/help/matlab/matlab_external/install-the-matlab-engine-for-python.html)
into the same virtual environment. Consult the [release compatibility table](https://www.mathworks.com/support/requirements/python-compatibility.html):
for example, it lists Python 3.11 for R2023b and R2024b. For MATLAB R2025b,
the following PyPI installation was tested in a fresh Python 3.11 environment:

```powershell
.\.venv\Scripts\python.exe -m pip install matlabengine==25.2.2
.\.venv\Scripts\python.exe -c "import matlab.engine; print('MATLAB Engine import OK')"
```

For another MATLAB release, select the matching Engine version from the
[PyPI release history](https://pypi.org/project/matlabengine/#history), as
explained by MathWorks; do not assume the newest Engine supports an older
MATLAB. Installing directly from `<MATLAB_ROOT>\extern\engines\python` may
require write permissions in the MATLAB installation directory and failed
with access denied in this test. Engine import alone does not verify a working
MATLAB license or numerical equivalence. For the synthetic comparison,
MATLAB R2025b and MATLAB Engine 25.2.2 were used; see the validation report.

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

The research input file's SHA-256 was
`14572d097cec554f2d2975c5ac4f47b84978710b381a219ef3cfe338bb2a8d77`.
Matching row counts alone does not establish that a new download is identical.
On Windows, check it from the project root with:

```powershell
Get-FileHash -Algorithm SHA256 .\data\raw\harga_eua_futures_2013_2026.csv
```

## ICEEMDAN files and verification

The adapter is included. Obtain the two exact research MATLAB files, with the
necessary use permissions, and place them relative to the project root:

| Relative path | SHA-256 |
| --- | --- |
| `source/iceemdan_ref_kode/iceemdan_backend.py` (included new adapter) | `aaf57b23c24c46292f32fe3ec752be276b8a6c852771a90a390bd4ce37981eea` |
| `source/iceemdan_ref_kode/colominas_matlab_reference/iceemdan.m` | `2e782012c0e19f97f260e5145dc31a1cb9eb3d83edc8f6bc1bcba216f9afb4d0` |
| `source/iceemdan_ref_kode/colominas_matlab_reference/emd.m` | `233a1d53bcea9ca797a073ab56c82076fc59ee246f66cb91760bb83a52f3fc61` |

1. Create `source/iceemdan_ref_kode/colominas_matlab_reference/` in the project
   root. Download [iceemdan.m from Zenodo](https://zenodo.org/records/5580793/files/iceemdan.m?download=1)
   and save it there as `iceemdan.m`. This is the Afanasyev v1.2 variant of
   Colominas's code and its downloaded bytes matched the research file. The
   notebook also checks its MD5: `649420601a0c758e739f096a63fc8073`. If a
   command-line client receives HTTP 403, try the link in a web browser;
   access can depend on the client or network. Verify the hash in either case.
2. Download the original [March 2007 EMD package](https://perso.ens-lyon.fr/patrick.flandrin/pack_emd.zip)
   from [Rilling and Flandrin's page](https://perso.ens-lyon.fr/patrick.flandrin/emd.html),
   subject to its applicable terms. Extract `package_emd/EMDs/emd.m` into
   `source/iceemdan_ref_kode/colominas_matlab_reference/`. The archive file
   was verified byte-for-byte against the research SHA-256 above.
3. Check each file's hash before execution; for example in PowerShell:

   ```powershell
   Get-FileHash -Algorithm SHA256 .\source\iceemdan_ref_kode\iceemdan_backend.py
   Get-FileHash -Algorithm SHA256 .\source\iceemdan_ref_kode\colominas_matlab_reference\iceemdan.m
   Get-FileHash -Algorithm SHA256 .\source\iceemdan_ref_kode\colominas_matlab_reference\emd.m
   ```

Do not change line endings or file contents after verification. The new
adapter fingerprints its own bytes, backend name and both MATLAB files; it
does not claim the original backend fingerprint. Matching a hash establishes
identity, not permission to redistribute. The original Python wrapper and
`iceemdan_rilling_flandrin.py` are neither included nor needed here.

## TimeMixer source

The five files under [source/TimeMixer-main](../source/TimeMixer-main/) are
unchanged copies of the local research source and match the five SHA-256 values
in the notebook. The bytes also match upstream commit
[`e24610583b36fdd8c76cc17a8df4e65759a5f460`](https://github.com/kwuking/TimeMixer/tree/e24610583b36fdd8c76cc17a8df4e65759a5f460);
this match does not prove the original research checkout's commit. License
and additional notices are in [THIRD_PARTY_NOTICES.md](../THIRD_PARTY_NOTICES.md).
Only the imports used by this notebook are provided, not the full upstream
TimeMixer project. The repository's `.gitattributes` preserves committed file
bytes on checkout so the notebook's raw-byte hash checks continue to match.

## Fingerprints, caches, and checkpoints

With the files above, the adapter fingerprint in the synthetic test was
`f7fefe5b0645616f56157b2bccc3e098e18624319940d4bc7fd9bd0f67df72a5`;
the original study backend fingerprint was
`82a7f2eda266b59d52d0b5c9f403235b4bc68c5106b8250b9be3379ca722851c`.
One-step and k-step ICEEMDAN–MLP cache/run identities include this fingerprint;
the original caches and checkpoints are not directly compatible with the new
adapter. Use a separate clean root without legacy caches; never edit cached
fingerprints or bypass checks. TimeMixer's run identity does not include the
ICEEMDAN fingerprint, but its checkpoints still require matching data, source,
protocol, scaler and runtime, so reuse is not guaranteed.

## Execute and reproducibility limits

Once the exact ICEEMDAN files, licensed MATLAB/Engine, Python packages and an
authorized CSV are in place, start Jupyter from the project root:

```powershell
.\.venv\Scripts\python.exe -m jupyterlab
```

Open [the notebook](../notebooks/EUA_NOTEBOOK_FINAL.ipynb), choose
`Python (EUA research)`, and execute cells in order only after reviewing the
warnings. Restart the kernel after changing source files. A full run without
matching caches and completed trial checkpoints can perform thousands of
ICEEMDAN decompositions and start or resume 36 one-step MLP, 36 k-step MLP,
and 192 TimeMixer grid-search trials. Supplying only the three selected
checkpoints does not prevent the other trials from running. This can take
substantial time and writes outputs and checkpoints to `results/` and
`artifacts/`. These can contain actual or derived prices; do not publish them
without permission. Saved notebook outputs may also contain those data.

The original selected checkpoints, scalers, caches, data and research results
are not included. The saved research results therefore cannot be reproduced
directly from this package. The archived selected TimeMixer protocol records
`torch_version` as `2.14.1+cpu`, which is part of its run identity; the
availability of that exact build has not been established. A different PyTorch
version, MATLAB release, hardware, data bytes, or random-number environment
may change results or invalidate caches. ICEEMDAN–MLP k-step validation also
has the data-leakage limitation documented in the notebook and README.

Load checkpoints only from trusted sources: the notebook uses PyTorch loading
with `weights_only=False`, which can execute code when the file is malicious.
