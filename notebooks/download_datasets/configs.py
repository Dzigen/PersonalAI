from typing import Dict, Union, Tuple
from datasets import load_dataset, load_from_disk, Dataset
import json

def download_hotpotqa(save_path: str) -> None:
    # https://huggingface.co/datasets/hotpotqa/hotpot_qa
    dataset = load_dataset("hotpotqa/hotpot_qa", "distractor", split="validation") # 7405
    dataset.save_to_disk(save_path)

def download_musique(save_path: str) -> None:
    # https://huggingface.co/datasets/dgslibisey/MuSiQue
    dataset = load_dataset("dgslibisey/MuSiQue", split="validation") # 6k
    dataset.save_to_disk(save_path)

def download_naturalquestions(save_path: str) -> None:
    # https://huggingface.co/datasets/sentence-transformers/natural-questions
    dataset = load_dataset("sentence-transformers/natural-questions", split="train") # 6k
    dataset.save_to_disk(save_path)

def download_triviaqa(save_path: str) -> None:
    # https://huggingface.co/datasets/mandarjoshi/trivia_qa
    dataset = load_dataset("mandarjoshi/trivia_qa", "rc.wikipedia", split='validation') # 7990
    dataset.save_to_disk(save_path)

def download_rubq2(save_path: str) -> None:
    # https://huggingface.co/datasets/d0rj/RuBQ_2.0
    qapairs_dataset = load_dataset("d0rj/RuBQ_2.0", split='test')
    qapairs_dataset.save_to_disk(f"{save_path}/qa_pairs")
    # https://huggingface.co/datasets/d0rj/RuBQ_2.0-paragraphs
    paragraphs_dataset = load_dataset("d0rj/RuBQ_2.0-paragraphs", split='paragraphs')
    paragraphs_dataset.save_to_disk(f"{save_path}/paragraphs")

def download_narrativeqa(save_path: str) -> None:
    # https://huggingface.co/datasets/illuin-conteb/narrative-qa
    qapairs_dataset = load_dataset("illuin-conteb/narrative-qa", "queries", split='train')
    qapairs_dataset.save_to_disk(f"{save_path}/queries")
    documents_dataset = load_dataset("illuin-conteb/narrative-qa", "documents", split='train')
    documents_dataset.save_to_disk(f"{save_path}/documents")

def download_timeqa(save_path: str) -> None:
    # https://huggingface.co/datasets/hugosousa/TimeQA
    dataset = load_dataset("hugosousa/TimeQA", split='test')
    dataset.save_to_disk(save_path)

DOWNLOAD_BENCHMARK_FUNC: Dict[str, object] = {
    'trivia_qa_rcwikipedia_validation': download_triviaqa,
    'rubq2_test': download_rubq2,
    'natural_questions_train': download_naturalquestions,
    'narrativeqa_test': download_narrativeqa,
    'hotpotqa_distractor_validation': download_hotpotqa,
    '2wikimultihopqa_dev': ..., # need to download manually via https://github.com/Alab-NII/2wikimultihop
    'musique_validation': download_musique,
    'timeqa_test': download_timeqa
}

def load_2wikimultihopqa(load_path: str) -> Dict:
    with open(f"{load_path}/dev.json", 'r', encoding='utf-8') as fd:
        dataset = json.load(fd)
    return dataset

def load_rubq2(load_path: str) -> Tuple[Dataset, Dataset]:
    qapairs_dataset = load_from_disk(f"{load_path}/qa_pairs")
    paragraphs_dataset = load_from_disk(f"{load_path}/paragraphs")
    return qapairs_dataset, paragraphs_dataset

def load_narrativeqa(load_path: str) -> Tuple[Dataset, Dataset]:
    queries_dataset = load_from_disk(f"{load_path}/queries")
    documents_dataset = load_from_disk(f"{load_path}/documents")
    return queries_dataset, documents_dataset

LOAD_BENCHMARK_FUNC: Dict[str, Union[Dataset, Dict]] = {
    'trivia_qa_rcwikipedia_validation': load_from_disk,
    'rubq2_test': load_rubq2,
    'natural_questions_train': load_from_disk,
    'narrativeqa_test': load_narrativeqa,
    'hotpotqa_distractor_validation': load_from_disk,
    '2wikimultihopqa_dev': load_2wikimultihopqa,
    'musique_validation': load_from_disk,
    'timeqa_test': load_from_disk
}