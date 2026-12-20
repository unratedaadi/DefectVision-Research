"""Lightweight Anomalib data namespace for Folder datasets."""
from anomalib._paths import extended_path
from anomalib import TaskType

__path__ = extended_path(__file__, "data")

from .base import AnomalibDataModule, AnomalibDataset
from .image.folder import Folder
from .predict import PredictDataset
from .utils import LabelName

__all__ = ["TaskType", "AnomalibDataModule", "AnomalibDataset", "Folder", "PredictDataset", "LabelName"]
