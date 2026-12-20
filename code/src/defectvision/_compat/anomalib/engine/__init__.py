"""Small Lightning Engine adapter compatible with the Anomalib 1.2 models."""
from pathlib import Path

from lightning.pytorch import Trainer
from lightning.pytorch.callbacks import ModelCheckpoint


class Engine:
    def __init__(self, default_root_dir, accelerator="auto", max_epochs=1, **kwargs):
        weights = Path(default_root_dir) / "weights"
        callback = ModelCheckpoint(
            dirpath=weights,
            filename="model",
            monitor=None,
            save_top_k=1,
            every_n_epochs=1,
            auto_insert_metric_name=False,
        )
        self.trainer = Trainer(
            default_root_dir=default_root_dir,
            accelerator=accelerator,
            devices=1,
            max_epochs=max_epochs,
            callbacks=[callback],
            **kwargs,
        )

    def fit(self, model, datamodule, ckpt_path=None):
        return self.trainer.fit(model=model, datamodule=datamodule, ckpt_path=ckpt_path)
