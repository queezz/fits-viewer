"""Public package API for fits_viewer."""

# Expose package version
from ._version import __version__

# Re-export main public symbols
from .viewer import FitsViewer, main as viewer_main, percentile_limits, clamp_percentiles
from .cli import main as cli_main

__all__ = [
    "__version__",
    "FitsViewer",
    "viewer_main",
    "cli_main",
    "percentile_limits",
    "clamp_percentiles",
]

