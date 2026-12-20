"""Lightweight Anomalib 1.2 namespace to avoid importing every model at startup."""
from enum import Enum

from ._paths import extended_path

__path__ = extended_path(__file__)
__version__ = "1.2.0"


class LearningType(str, Enum):
    ONE_CLASS = "one_class"
    ZERO_SHOT = "zero_shot"
    FEW_SHOT = "few_shot"


class TaskType(str, Enum):
    CLASSIFICATION = "classification"
    DETECTION = "detection"
    SEGMENTATION = "segmentation"
