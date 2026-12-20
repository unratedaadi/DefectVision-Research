"""Load Anomalib image models lazily."""
from importlib import import_module

from anomalib._paths import extended_path

__path__ = extended_path(__file__, "models/image")

__all__ = ["EfficientAd", "Patchcore"]


def __getattr__(name):
    if name == "EfficientAd":
        return getattr(import_module(".efficient_ad", __name__), name)
    if name == "Patchcore":
        return getattr(import_module(".patchcore", __name__), name)
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
