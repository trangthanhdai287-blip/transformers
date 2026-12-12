from transformers.models.qwen2.configuration_qwen2 import Qwen2Config as _ZenithAIVNBaseConfig

class ZenithAIVNConfig(_ZenithAIVNBaseConfig):
    model_type = "zenithaivn"

    def __init__(self, **kwargs):
        super().__init__(**kwargs)
        self.model_type = "zenithaivn"

__all__ = ["ZenithAIVNConfig"]
