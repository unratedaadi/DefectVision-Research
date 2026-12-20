from anomalib._paths import extended_path

__path__ = extended_path(__file__, "data/image")

from .folder import Folder

__all__ = ["Folder"]
