"""Load Anomalib model classes lazily to avoid importing unrelated models."""
from importlib import import_module

from anomalib._paths import extended_path

__path__ = extended_path(__file__, "models")

__all__ = ["AnomalyModule", "EfficientAd", "Patchcore"]


def __getattr__(name):
    if name == "AnomalyModule":
        return import_module(".components", __name__).AnomalyModule
    if name in {"EfficientAd", "Patchcore"}:
        model_name = "efficient_ad" if name == "EfficientAd" else "patchcore"
        return getattr(import_module(f".image.{model_name}", __name__), name)
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
