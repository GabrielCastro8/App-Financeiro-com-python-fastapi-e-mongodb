from pydantic import BaseModel
from typing import Literal

class Transacao(BaseModel):
    descricao: str
    valor: float
    tipo: Literal["entrada", "saida"]
    categoria: str