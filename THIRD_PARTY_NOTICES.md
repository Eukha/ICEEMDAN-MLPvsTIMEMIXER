# Third-party source notices

This file records the source, attribution, and license information established
for the code used by this notebook. A hash establishes byte identity, not
copyright ownership or permission. The notebook and custom adapter do not
acquire a license merely by being named here.

## TimeMixer: source files included

- Developers: Shiyu Wang, Haixu Wu, Xiaoming Shi, Tengge Hu, Huakun Luo,
  Lintao Ma, James Y. Zhang, and Jun Zhou.
- Research: Wang et al., *TimeMixer: Decomposable Multiscale Mixing for Time
  Series Forecasting*, ICLR 2024. [Paper](https://openreview.net/forum?id=7oLshfEIC2).
- Original project: [kwuking/TimeMixer](https://github.com/kwuking/TimeMixer).
- The five included research files match the notebook's embedded SHA-256
  checks and are byte-identical to upstream commit
  [`e24610583b36fdd8c76cc17a8df4e65759a5f460`](https://github.com/kwuking/TimeMixer/tree/e24610583b36fdd8c76cc17a8df4e65759a5f460).
  This establishes a content match, not the identity of the research checkout.
- TimeMixer's [Apache License 2.0](source/TimeMixer-main/LICENSE) is preserved.
  The following files are copied without modifying their contents:

| File relative to `source/TimeMixer-main/` | SHA-256 |
| --- | --- |
| `models/TimeMixer.py` | `817d62f4aac54c8566e560f6d3785856e31c8ee51460279ee3d0a4823f11d4be` |
| `layers/Autoformer_EncDec.py` | `48745b4bb647355e9845792a855df9c59fd7df7fcc664c765351fec390c4073e` |
| `layers/Embed.py` | `ab492ea2f68459bbcf3cbffdd1beb75b24d0d70248d017a313a3b470316aaa2b` |
| `layers/StandardNorm.py` | `cc1c0bc65b7b094bbe83f988fb05b86272a59638c030c3781aa52ce8880379df` |
| `utils/timefeatures.py` | `2414683a009c1bc0ffe8306aeca00800f95f76dc485db8121c1fc36ae87a7971` |

Additional upstream attributions are retained separately without changing the
hash-checked Python source:

- **Time-Series-Library and Autoformer:** THUML @ Tsinghua University,
  copyright 2021, [MIT license](third_party_licenses/THUML-MIT.txt).
  The TimeMixer project acknowledges these projects; `Autoformer_EncDec.py`
  matches a [Time-Series-Library version](https://github.com/thuml/Time-Series-Library/tree/4e938a1767106324dd753b2a44832bf870a0252e),
  and other files have substantial overlap. See also the
  [Autoformer source](https://github.com/thuml/Autoformer/tree/51c7d416ae120b805fd5beef2f4ccf7de496a6ff).
- **RevIN:** Electronics and Telecommunications Research Institute (ETRI),
  copyright 2022, [MIT license](third_party_licenses/RevIN-MIT.txt).
  `StandardNorm.py` refers to RevIN and has substantial overlap with the
  [original implementation](https://github.com/ts-kim/RevIN/blob/fee40bc6c87cb536d048bcf1c14c4ed644b875e1/RevIN.py).
  Reference: Kim et al., *Reversible Instance Normalization for Accurate
  Time-Series Forecasting against Distribution Shift*, ICLR 2022,
  [paper](https://openreview.net/forum?id=cGDAkQo1C0p). The precise lineage
  of the local copy has not been independently established.
- **GluonTS:** Amazon.com, Inc. or its affiliates, copyright 2018–2019,
  Apache-2.0. The [GluonTS NOTICE](third_party_licenses/GluonTS-NOTICE.txt)
  is retained. Time-Series-Library explicitly identifies its
  [time features](https://github.com/thuml/Time-Series-Library/blob/4e938a1767106324dd753b2a44832bf870a0252e/utils/timefeatures.py)
  as derived from GluonTS; the TimeMixer file substantially overlaps that
  version. The exact historical revision used by the research is unknown.
  [GluonTS source](https://github.com/awslabs/gluonts/tree/d60556ca71167a3ec1ea807b491dd982d1de2112).
- `Embed.py` and `timefeatures.py` also resemble the Apache-2.0
  [Informer2020 project](https://github.com/zhouhaoyi/Informer2020); this is
  an inferred additional lineage, not a claim about the direct source.

The original TimeMixer distribution also contains `data_provider/m4.py`,
`utils/losses.py`, and `utils/m4_summary.py` with Element AI CC BY-NC 4.0
notices and patent-related terms. Those files are **not** needed by the
notebook and are not included in this subset. This is not a complete copy of
the upstream TimeMixer project.

## MATLAB-only adapter

The included [custom adapter](source/iceemdan_ref_kode/iceemdan_backend.py)
was newly written for this publication variant, following the research
wrapper's MATLAB calling protocol. It calls separately
obtained MATLAB code and contains no ICEEMDAN algorithm implementation. The
original research wrapper and `iceemdan_rilling_flandrin.py` are not included
or required by this variant; their redistribution rights have not been
established. See the [validation report](docs/MATLAB_WRAPPER_VALIDATION.md)
for the adapter's limited synthetic equivalence test.

## External MATLAB references: not included

The research `iceemdan.m` credits **Marcelo A. Colominas**, last version
25 February 2015, and **Dmitriy O. Afanasyev** for the v1.2 changes dated
1 September 2015. The [Afanasyev repository](https://github.com/dmafanasyev/ADAnalysis/tree/77c1c47fc6e51ccff067ce33abd1bcc3316a7bc8)
states GPL version 2 and includes its [license](https://github.com/dmafanasyev/ADAnalysis/blob/77c1c47fc6e51ccff067ce33abd1bcc3316a7bc8/LICENSE.txt).
Its pinned `iceemdan.m` matches the research file except for one final LF
byte. The [Zenodo record](https://zenodo.org/records/5580793) provides an
[iceemdan.m download](https://zenodo.org/records/5580793/files/iceemdan.m?download=1)
whose bytes match the study's file; the record describes CC BY 4.0. The file is
not bundled here while its complete multi-author license chain is unresolved.
Review the applicable terms before use or redistribution.
Colominas's separately published [CEEMDAN project](https://github.com/macolominas/CEEMDAN)
has an MIT license, but its `ceemdan.m` is not byte-identical to the study's
Afanasyev-modified file. References: Colominas et al. (2014),
[doi:10.1016/j.bspc.2014.06.009](https://doi.org/10.1016/j.bspc.2014.06.009),
and Torres et al. (2011),
[doi:10.1109/ICASSP.2011.5947265](https://doi.org/10.1109/ICASSP.2011.5947265).

The research `emd.m` is the March 2007 implementation by **Gabriel Rilling**
and **Patrick Flandrin**, with references to work with Paulo Gonçalves. The
authors' [original EMD package](https://perso.ens-lyon.fr/patrick.flandrin/pack_emd.zip)
contains a byte-identical `package_emd/EMDs/emd.m`. Its redistribution terms
were not established from the original release, so this file is not bundled.
See Rilling, Flandrin and Gonçalves (2003), *On Empirical Mode Decomposition
and its Algorithms*, IEEE-EURASIP NSIP, and the authors'
[EMD page](https://perso.ens-lyon.fr/patrick.flandrin/emd.html).

Exact expected SHA-256 values, the `iceemdan.m` MD5, download locations and
placement instructions are in the [setup guide](docs/DEPENDENCIES.md#iceemdan-files-and-verification).

MATLAB and MATLAB Engine for Python are proprietary MathWorks software and
are not included. The data provider's terms are separate from these code
licenses; historical data and data-derived outputs are not included here.
