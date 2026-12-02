"""MATLAB-only adapter for the EUA research notebook.

The ICEEMDAN algorithm is supplied separately as MATLAB source files. This
adapter contains no EMD or ICEEMDAN implementation and does not import the
research Python port. Its fingerprint deliberately identifies this adapter and
the actual MATLAB files, not the research backend's historical fingerprint.
"""

from __future__ import annotations

import hashlib
from pathlib import Path

import numpy as np

_BACKEND_NAME = 'matlab_original'
_MATLAB_FILES = Path(__file__).resolve().parent / 'colominas_matlab_reference'
_engine = None


def set_backend(name: str):
    """Accept only the research notebook's MATLAB backend."""
    if name != _BACKEND_NAME:
        raise ValueError('This adapter supports only matlab_original')


def backend_name():
    return _BACKEND_NAME


def fingerprint():
    """Fingerprint this adapter and both actual MATLAB files, without aliasing."""
    paths = (
        Path(__file__).resolve(),
        _MATLAB_FILES / 'iceemdan.m',
        _MATLAB_FILES / 'emd.m',
    )
    digest = hashlib.sha256(b'EUA_MATLAB_ONLY_ADAPTER_V1\0')
    digest.update(_BACKEND_NAME.encode('utf-8'))
    for path in paths:
        data = path.read_bytes()
        name = path.name.encode('utf-8')
        digest.update(len(name).to_bytes(4, 'big'))
        digest.update(name)
        digest.update(len(data).to_bytes(8, 'big'))
        digest.update(data)
    return digest.hexdigest()


def _get_engine():
    global _engine
    if _engine is None:
        try:
            import matlab.engine
        except ImportError as error:
            raise RuntimeError('MATLAB Engine for Python is required') from error
        for name in ('iceemdan.m', 'emd.m'):
            path = _MATLAB_FILES / name
            if not path.is_file():
                raise FileNotFoundError(path)
        _engine = matlab.engine.start_matlab()
        _engine.addpath(str(_MATLAB_FILES), nargout=0)
    return _engine


def iceemdan_colominas(x, Nstd=0.2, NR=50, MaxIter=40, SNRFlag=1, seed=42):
    """Call the exact MATLAB implementation with the research input protocol."""
    values = np.asarray(x, dtype=np.float64).ravel()
    if len(values) < 8 or not np.isfinite(values).all():
        raise ValueError('Signal must be a finite real vector of length >= 8')

    import matlab

    engine = _get_engine()
    engine.rng(float(seed), 'twister', nargout=0)
    row = matlab.double([values.tolist()])
    result = np.asarray(
        engine.iceemdan(row, float(Nstd), float(NR), float(MaxIter),
                        float(SNRFlag), nargout=1),
        dtype=np.float64,
    )
    if result.ndim != 2 or result.shape[1] != len(values):
        raise RuntimeError('Unexpected MATLAB output shape ' + str(result.shape))
    if not np.allclose(result.sum(axis=0), values, rtol=0, atol=1e-7):
        raise RuntimeError('MATLAB decomposition reconstruction error too large')
    return result


def close_matlab():
    global _engine
    if _engine is not None:
        _engine.quit()
        _engine = None
