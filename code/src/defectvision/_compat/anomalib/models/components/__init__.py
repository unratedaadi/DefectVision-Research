"""Import only the common AnomalyModule base class."""
from importlib import import_module

from anomalib._paths import extended_path

__path__ = extended_path(__file__, "models/components")

from .base.anomaly_module import AnomalyModule

__all__ = [
    "AnomalyModule",
    "MemoryBankMixin",
    "DynamicBufferMixin",
    "KCenterGreedy",
    "TimmFeatureExtractor",
    "GaussianBlur2d",
]


def __getattr__(name):
    if name in {"AnomalyModule", "MemoryBankMixin", "DynamicBufferMixin"}:
        return getattr(import_module(".base", __name__), name)
    if name == "KCenterGreedy":
        return getattr(import_module(".sampling", __name__), name)
    if name == "TimmFeatureExtractor":
        return getattr(import_module(".feature_extractors", __name__), name)
    if name == "GaussianBlur2d":
        return getattr(import_module(".filters", __name__), name)
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
