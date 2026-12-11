"""
Tiện ích đăng ký kiến trúc `zenithaivn` (`ZenithAIVNConfig`, `ZenithAIVNModel`, `ZenithAIVNForCausalLM`)
vào các bảng ánh xạ Auto (`AutoConfig`, `AutoModel`, `AutoModelForCausalLM`) của `transformers`.
"""

from typing import Tuple, Type


def register_zenithaivn_in_transformers(
    config_cls: Type,
    model_cls: Type,
    causal_lm_cls: Type,
    model_type: str = "zenithaivn",
) -> Tuple[str, str]:
    """Đăng ký `zenithaivn` vào các Auto class & registry hiện hành của `transformers`."""
    from transformers import AutoConfig, AutoModel, AutoModelForCausalLM
    from transformers.models.auto import configuration_auto, modeling_auto

    AutoConfig.register(model_type, config_cls, exist_ok=True)
    AutoModel.register(config_cls, model_cls, exist_ok=True)
    AutoModelForCausalLM.register(config_cls, causal_lm_cls, exist_ok=True)

    # Bổ sung trực tiếp vào CONFIG_MAPPING_NAMES nếu tồn tại
    if hasattr(configuration_auto, "CONFIG_MAPPING_NAMES"):
        configuration_auto.CONFIG_MAPPING_NAMES[model_type] = "ZenithAIVNConfig"

    # Bổ sung trực tiếp vào MODEL_MAPPING_NAMES & MODEL_FOR_CAUSAL_LM_MAPPING_NAMES nếu tồn tại
    if hasattr(modeling_auto, "MODEL_MAPPING_NAMES"):
        modeling_auto.MODEL_MAPPING_NAMES[model_type] = "ZenithAIVNModel"
    if hasattr(modeling_auto, "MODEL_FOR_CAUSAL_LM_MAPPING_NAMES"):
        modeling_auto.MODEL_FOR_CAUSAL_LM_MAPPING_NAMES[model_type] = "ZenithAIVNForCausalLM"

    for cls in (model_cls, causal_lm_cls):
        if hasattr(cls, "register_for_auto_class"):
            pass

    return model_type, causal_lm_cls.__name__
