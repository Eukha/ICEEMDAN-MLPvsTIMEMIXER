# MATLAB-only adapter: validation and limits

This publication variant uses a newly written MATLAB-only adapter; the
original study notebook and source were not changed. The adapter contains no
ICEEMDAN algorithm implementation. It retains the original MATLAB call,
per-call random seed, parameters, row input, output orientation and output
checks. The original Python port is not imported or required by this adapter.

## Synthetic comparison

The original research wrapper and the new adapter were tested in separate
MATLAB Engine sessions against the same two exact MATLAB research files.
Each call reset the MATLAB random generator to the same seed. All inputs were
synthetic, each with 96 observations; no research data or model training were
used. Settings were `Nstd=0.2`, `NR=50`, `MaxIter=40`, `SNRFlag=1`, and
`seed=20261029`. The test environment used MATLAB R2025b, MATLAB Engine
25.2.2, Python 3.11.9 and NumPy 2.4.6.

| Synthetic input and form | Output shape | Exact matrix match | Maximum reconstruction error |
| --- | --- | --- | --- |
| Trend plus sinusoid, 1-D array | 3 × 96 | Yes | 4.44e-16 |
| Two scales, column array | 3 × 96 | Yes | 2.22e-16 |
| Seeded noise, Python list | 6 × 96 | Yes | 8.88e-16 |

Exact match means `numpy.array_equal` between the two decomposition matrices;
the maximum absolute difference was zero for each case. Reconstruction error
is the maximum absolute difference between the sum of components and input.
These results establish agreement only for the tested inputs, parameters,
files and environment, not for all inputs, MATLAB versions, or final model
results. The complete notebook was not executed in this comparison.

## Identity and compatibility

| Item | SHA-256 |
| --- | --- |
| New adapter | `aaf57b23c24c46292f32fe3ec752be276b8a6c852771a90a390bd4ce37981eea` |
| MATLAB `iceemdan.m` | `2e782012c0e19f97f260e5145dc31a1cb9eb3d83edc8f6bc1bcba216f9afb4d0` |
| MATLAB `emd.m` | `233a1d53bcea9ca797a073ab56c82076fc59ee246f66cb91760bb83a52f3fc61` |
| New adapter fingerprint | `f7fefe5b0645616f56157b2bccc3e098e18624319940d4bc7fd9bd0f67df72a5` |
| Original study backend fingerprint | `82a7f2eda266b59d52d0b5c9f403235b4bc68c5106b8250b9be3379ca722851c` |

The fingerprints differ by design: they identify different backend source
bytes and fingerprint definitions. Equality on synthetic inputs does not make
the original ICEEMDAN–MLP caches or checkpoints compatible with the new run
identity. Do not alter the fingerprint or integrity checks. See the
[setup guide](DEPENDENCIES.md#fingerprints-caches-and-checkpoints) for the
impact on caches, checkpoints and a full run.
