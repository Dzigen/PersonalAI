from typing import Dict
from .connectors import LocalEmbedderConnector, PersonalAIRemoteEmbedderConnector, StubEmbedderConnector

from .connectors.configs import DEFAULT_LOCALEMB_CONFIG, DEFAULT_PAIHFREMOTEEMB_CONFIG, DEFAULT_STUBEMB_CONFIG
from .utils import AbstractEmbedderConnector, EmbedderConnectorConfig


DEFAULT_EMBEDDER_CONFIGS: Dict[str, EmbedderConnectorConfig] = {
    'local': DEFAULT_LOCALEMB_CONFIG,
    'pai-hf-remote': DEFAULT_PAIHFREMOTEEMB_CONFIG,
    'stub': DEFAULT_STUBEMB_CONFIG
}

AVAILABLE_EMBEDDER_CONNECTORS: Dict[str, AbstractEmbedderConnector] = {
    'local': LocalEmbedderConnector,
    'pai-hf-remote': PersonalAIRemoteEmbedderConnector,
    'stub': StubEmbedderConnector
}
