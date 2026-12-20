"""Locate the installed Anomalib 1.2 modules without importing its eager root."""
from importlib.metadata import distribution
from pathlib import Path

ANOMALIB_ROOT = Path(distribution("anomalib").locate_file("anomalib"))


def extended_path(local_file: str, subpath: str = "") -> list[str]:
    local = Path(local_file).parent
    installed = ANOMALIB_ROOT / subpath
    return [str(local), str(installed)]
