# задаем правила данным классом
from dataclasses import dataclass



@dataclass
class CreationRule:
    regex: str
