from abc import abstractmethod
from dataclasses import dataclass, field
from copy import deepcopy

from typing import Dict, Union, Tuple, List
from ..utils.data_structs import BaseConfigOperations


@dataclass
class EmbedderConnectorConfig(BaseConfigOperations):
    """TODO"""
    model_name: str = 'intfloat/multilingual-e5-base'
    prompts: Union[None, Dict] = field(default_factory=lambda: {"query": "query: ", "passage": "passage: "})
    query_prompt_name: Union[None, str] = 'query'
    passage_prompt_name: Union[None, str] = 'passage'
    normalize_embeddings: bool = True
    conn_params: Dict = field(default_factory=lambda: {'host': 'localhost', 'port': 11437, 'timeout': 560, 'trials': 5})
    ext_params: Dict = field(default_factory=lambda: {'batch_size': 16, 'device': 'cuda'})

    def to_str(self):
        str_mainparam = ";".join(list(map(lambda p: f"{p[0]}={p[1]}", sorted(
            [(k, str(v)) for k, v in self.main_param.items()], key=lambda p: p[0]))))
        str_creds = ";".join(list(map(lambda p: f"{p[0]}={p[1]}", sorted(
            [(k, str(v)) for k, v in self.credentials.items() if k not in ['host', 'port']], key=lambda p: p[0]))))
        return f"{str_mainparam}|{str_creds}"

    @staticmethod
    def from_dict(dict_config: Dict):
        dictconfig_copy = deepcopy(dict_config)
        formated_config = EmbedderConnectorConfig(**dictconfig_copy)
        formated_config.formate_fields()
        return formated_config

    def formate_fields(self):
        pass

class AbstractEmbedderConnector:
    CONNECTOR_KW: Union[None, str] = None
    config: Union[None, EmbedderConnectorConfig] = None

    @abstractmethod
    def check_connection(self) -> bool:
        pass

    @abstractmethod
    def close_connection(self) -> None:
        pass

    @abstractmethod
    def open_connection(self) -> None:
        pass

    @abstractmethod
    def encode(self, text: List[str], **kwargs) -> List[List[float]]:
        """Метод предназначен для кодирования произвольных текстов в векторные представления.

        :param queries: Список текстов.
        :type queries: List[str]
        :return: Список эмбеддингов текстов.
        :rtype: List[List[float]]
        """
        pass
        
    @abstractmethod
    def encode_queries(self, queries: List[str], **kwargs) -> List[List[float]]:
        """Метод предназначен для кодирования текстовых запросов в векторные представления.

        :param queries: Список текстовых запросов.
        :type queries: List[str]
        :return: Список эмбеддингов запросов.
        :rtype: List[List[float]]
        """
        pass

    @abstractmethod
    def encode_passages(self, passages: List[str], **kwargs) -> List[List[float]]:
        """Метод предназначен для кодирования текстовых пассажей/документов в векторные представления.

        :param passages: Список текстов документов.
        :type passages: List[str]
        :return: Список эмбеддингов документов.
        :rtype: List[List[float]]
        """
        pass

    def __del__(self) -> None:
        self.close_connection()
