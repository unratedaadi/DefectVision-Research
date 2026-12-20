"""Avoid importing unrelated memory-bank and feature-extractor components."""
from anomalib._paths import extended_path

__path__ = extended_path(__file__, "models/components/base")

from .anomaly_module import AnomalyModule

__all__ = ["AnomalyModule"]


def __getattr__(name):
    if name == "MemoryBankMixin":
        from .memory_bank_module import MemoryBankMixin

        return MemoryBankMixin
    if name == "DynamicBufferMixin":
        from .dynamic_buffer import DynamicBufferMixin

        return DynamicBufferMixin
    raise AttributeError(f"module {__name__!r} has no attribute {name!r}")
