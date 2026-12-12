from transformers import AutoConfig, AutoModel, AutoModelForCausalLM
from transformers.models.qwen2.modeling_qwen2 import (
    Qwen2ForCausalLM as _ZenithAIVNBaseForCausalLM,
    Qwen2Model as _ZenithAIVNBaseModel,
    Qwen2PreTrainedModel as _ZenithAIVNBasePreTrainedModel,
)

try:
    from .configuration_zenithaivn import ZenithAIVNConfig
except ImportError:
    from configuration_zenithaivn import ZenithAIVNConfig

class ZenithAIVNPreTrainedModel(_ZenithAIVNBasePreTrainedModel):
    config_class = ZenithAIVNConfig

class ZenithAIVNModel(_ZenithAIVNBaseModel):
    config_class = ZenithAIVNConfig

class ZenithAIVNForCausalLM(_ZenithAIVNBaseForCausalLM):
    config_class = ZenithAIVNConfig

AutoConfig.register("zenithaivn", ZenithAIVNConfig, exist_ok=True)
AutoModel.register(ZenithAIVNConfig, ZenithAIVNModel, exist_ok=True)
AutoModelForCausalLM.register(ZenithAIVNConfig, ZenithAIVNForCausalLM, exist_ok=True)
ZenithAIVNModel.register_for_auto_class("AutoModel")
ZenithAIVNForCausalLM.register_for_auto_class("AutoModelForCausalLM")
__all__ = ["ZenithAIVNConfig", "ZenithAIVNPreTrainedModel", "ZenithAIVNModel", "ZenithAIVNForCausalLM"]
