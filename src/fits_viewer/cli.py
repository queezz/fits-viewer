from __future__ import annotations
import argparse, os, sys
import numpy as np
from astropy.io import fits
from pyqtgraph.Qt import QtWidgets
from .viewer import FitsViewer

def _load_cube(path: str) -> np.ndarray:
    with fits.open(path, memmap=True) as hdul:
        data = hdul[0].data
    if data is None:
        raise ValueError("No primary data in FITS file.")
    data = np.asarray(data)
    # Accept (frames, y, x) or (y, x, frames)
    if data.ndim == 2:
        data = data[None, ...]
    elif data.shape[0] not in (1, 2) and data.ndim == 3 and data.shape[0] not in (data.shape[-1],):
        # assume (y, x, frames) → move axis
        if data.shape[-1] < 64:  # heuristic; small last dim likely frames
            data = np.moveaxis(data, -1, 0)
    return data

def build_parser() -> argparse.ArgumentParser:
    p = argparse.ArgumentParser(
        prog="fits-viewer",
        description="Interactive FITS cube viewer with PyQtGraph."
    )
    p.add_argument("fits_path", help="Path to FITS file")
    p.add_argument("--lo", type=float, default=1.0, help="low percentile")
    p.add_argument("--hi", type=float, default=99.0, help="high percentile")
    p.add_argument("--equal", action="store_true", help="lock aspect equal")
    p.add_argument("--win", default=None, help='window size WxH (e.g. "1200x800")')
    return p

def _parse_win(s: str | None):
    if not s: return None
    try:
        w, h = s.lower().split("x")
        return (int(w), int(h))
    except Exception:
        raise SystemExit("Invalid --win format. Use WxH, e.g. 1200x800")

def main(argv: list[str] | None = None) -> None:
    args = build_parser().parse_args(argv)
    cube = _load_cube(args.fits_path)
    app = QtWidgets.QApplication.instance() or QtWidgets.QApplication(sys.argv)
    w = FitsViewer(
        data=cube,
        file_path=os.path.abspath(args.fits_path),
        lo=args.lo,
        hi=args.hi,
        aspect_equal=args.equal,
        window_size_px=_parse_win(args.win),
    )
    w.show()
    sys.exit(app.exec())
