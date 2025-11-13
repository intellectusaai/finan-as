"""
Módulo para gerenciamento de transações financeiras.
"""
from dataclasses import dataclass, asdict
from datetime import datetime
from enum import Enum
from typing import Optional


class TransactionType(Enum):
    """Tipo de transação."""
    RECEITA = "receita"
    DESPESA = "despesa"


@dataclass
class Transaction:
    """Representa uma transação financeira."""

    id: str
    descricao: str
    valor: float
    tipo: TransactionType
    categoria: str
    data: datetime
    observacoes: Optional[str] = None

    def to_dict(self) -> dict:
        """Converte a transação para dicionário."""
        return {
            'id': self.id,
            'descricao': self.descricao,
            'valor': self.valor,
            'tipo': self.tipo.value,
            'categoria': self.categoria,
            'data': self.data.isoformat(),
            'observacoes': self.observacoes
        }

    @classmethod
    def from_dict(cls, data: dict) -> 'Transaction':
        """Cria uma transação a partir de um dicionário."""
        return cls(
            id=data['id'],
            descricao=data['descricao'],
            valor=float(data['valor']),
            tipo=TransactionType(data['tipo']),
            categoria=data['categoria'],
            data=datetime.fromisoformat(data['data']),
            observacoes=data.get('observacoes')
        )

    def __str__(self) -> str:
        """Representação em string da transação."""
        tipo_str = "+" if self.tipo == TransactionType.RECEITA else "-"
        return f"{self.data.strftime('%d/%m/%Y')} | {tipo_str}R$ {self.valor:.2f} | {self.categoria} | {self.descricao}"
