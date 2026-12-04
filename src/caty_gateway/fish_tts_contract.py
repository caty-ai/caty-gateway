import os


SUPPORTED_MODELS = ("s1", "s2-pro", "s2.1-pro", "s3-pro")
DEFAULT_MODEL = "s3-pro"
LEGACY_MODEL_ALIAS = "speech-01-turbo"
DISCONTINUED_FREE_MODEL = "s2.1-pro-free"
_INFERENCE_CONTRACT_PREFIX = "fish-tts-v1"
_UNSET = object()


class FishModelError(RuntimeError):
    """FISH_MODEL names an invalid, retired, or discontinued model."""


def _normalize(raw_value):
    if raw_value is None:
        return ""
    return str(raw_value).strip()


def _supported_models_message():
    return ", ".join(SUPPORTED_MODELS)


def resolve_model(raw_value=_UNSET):
    if raw_value is _UNSET:
        raw_value = os.environ.get("FISH_MODEL")
    model = _normalize(raw_value)
    if not model:
        return DEFAULT_MODEL
    # Retired names are matched case-insensitively only to pick the specific
    # message; every accepted value is still exact lowercase.
    if model.lower() == LEGACY_MODEL_ALIAS:
        raise FishModelError(
            f"FISH_MODEL={LEGACY_MODEL_ALIAS} is no longer supported. "
            f"Use {DEFAULT_MODEL} (or unset FISH_MODEL to use the default)."
        )
    if model.lower() == DISCONTINUED_FREE_MODEL:
        raise FishModelError(
            f"FISH_MODEL={DISCONTINUED_FREE_MODEL} was discontinued by Fish Audio on 2026-11-30 "
            f"and is no longer supported. Use {DEFAULT_MODEL} (or unset FISH_MODEL to use the default)."
        )
    if model not in SUPPORTED_MODELS:
        raise FishModelError(
            f"Invalid FISH_MODEL={model!r}. Supported values: {_supported_models_message()}."
        )
    return model


def inference_contract_version(raw_value=_UNSET):
    return f"{_INFERENCE_CONTRACT_PREFIX}-{resolve_model(raw_value)}"
