from dataclasses import dataclass, field
from typing import Dict, Union
from copy import deepcopy

from .utils import EmbedderConnectorConfig, AbstractEmbedderConnector
from .configs import DEFAULT_EMBEDDER_CONFIGS, AVAILABLE_EMBEDDER_CONNECTORS
from ..utils.data_structs import BaseConfigOperations


@dataclass
class EmbedderDriverConfig(BaseConfigOperations):
    """Конфигурация драйвера LLM-агента.

    :param name: Ключ коннектора, который будет использован ('local', 'pai-hf-remote' и тд).
    :type name: str
    :param agent_config: Конфигурация выбранного коннектора либо словарь с параметрами этой конфигурации.
    :type embedder_config: Union[Dict, EmbedderConnectorConfig]
    """
    name: str = 'ollama'
    embedder_config: Union[Dict, EmbedderConnectorConfig] = field(default_factory=lambda: DEFAULT_EMBEDDER_CONFIGS['local'])

    def to_str(self):
        """Формирует строковое представление конфигурации драйвера."""
        self.formate_fields()
        return f"{self.name}|{self.agent_config.to_str()}"

    def formate_fields(self):
        """Приводит поле embedder_config к согласованному типу."""
        if isinstance(self.agent_config, dict):
            self.embedder_config = EmbedderConnectorConfig.from_dict(self.embedder_config)

    @staticmethod
    def from_dict(dict_config: Dict):
        """Создаёт экземпляр EmbedderDriverConfig на основе словаря.

        :param dict_config: Словарь с ключами, соответствующими полям конфигурации.
        :type dict_config: Dict
        :return: Нормализованная конфигурация драйвера к embedder-моделе.
        :rtype: AgentDriverConfig
        """
        dictconfig_copy = deepcopy(dict_config)
        formated_config = EmbedderDriverConfig(**dictconfig_copy)
        formated_config.formate_fields()
        return formated_config


class EmbedderDriver:
    """Компонента для инициализации подключения к заданной embedder-моделе."""
    @staticmethod
    def select(config: Union[Dict, EmbedderDriverConfig] = EmbedderDriverConfig()) -> AbstractEmbedderConnector:
        """Метод предназначен для выбора способа подключения к Embedder API.

        :param config: Конфигурация драйвера либо словарь с параметрами.
        :type config: Union[Dict, EmbedderDriverConfig]
        :return: Инициализированный коннектор, реализующий интерфейс AbstractEmbedderConnector.
        :rtype: AbstractAgentConnector
        """
        if isinstance(config, dict):
            config: EmbedderDriverConfig = EmbedderDriverConfig.from_dict(config)
        else:
            config.formate_fields()

        return AVAILABLE_EMBEDDER_CONNECTORS[config.name](config.agent_config)
