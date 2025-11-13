"""
Módulo para gerenciamento de categorias financeiras.
"""
from typing import List, Dict


class Categories:
    """Gerenciador de categorias de receitas e despesas."""

    CATEGORIAS_DESPESA = [
        "Alimentação",
        "Transporte",
        "Moradia",
        "Saúde",
        "Educação",
        "Lazer",
        "Vestuário",
        "Serviços",
        "Impostos",
        "Investimentos",
        "Outras Despesas"
    ]

    CATEGORIAS_RECEITA = [
        "Salário",
        "Freelance",
        "Investimentos",
        "Presente",
        "Vendas",
        "Outras Receitas"
    ]

    @classmethod
    def get_categorias_despesa(cls) -> List[str]:
        """Retorna lista de categorias de despesas."""
        return cls.CATEGORIAS_DESPESA.copy()

    @classmethod
    def get_categorias_receita(cls) -> List[str]:
        """Retorna lista de categorias de receitas."""
        return cls.CATEGORIAS_RECEITA.copy()

    @classmethod
    def get_todas_categorias(cls) -> Dict[str, List[str]]:
        """Retorna todas as categorias organizadas por tipo."""
        return {
            'receitas': cls.get_categorias_receita(),
            'despesas': cls.get_categorias_despesa()
        }

    @classmethod
    def validar_categoria(cls, categoria: str, tipo: str) -> bool:
        """Valida se uma categoria existe para o tipo especificado."""
        if tipo.lower() == 'receita':
            return categoria in cls.CATEGORIAS_RECEITA
        elif tipo.lower() == 'despesa':
            return categoria in cls.CATEGORIAS_DESPESA
        return False
