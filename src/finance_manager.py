"""
Módulo principal para gerenciamento de finanças pessoais.
"""
import json
import uuid
from datetime import datetime
from pathlib import Path
from typing import List, Optional, Dict
from collections import defaultdict

from .transaction import Transaction, TransactionType
from .categories import Categories


class FinanceManager:
    """Gerenciador de finanças pessoais."""

    def __init__(self, data_file: str = "data/financas.json"):
        """
        Inicializa o gerenciador de finanças.

        Args:
            data_file: Caminho para o arquivo de dados JSON
        """
        self.data_file = Path(data_file)
        self.transactions: List[Transaction] = []
        self._ensure_data_dir()
        self._load_data()

    def _ensure_data_dir(self):
        """Garante que o diretório de dados existe."""
        self.data_file.parent.mkdir(parents=True, exist_ok=True)

    def _load_data(self):
        """Carrega dados do arquivo JSON."""
        if self.data_file.exists():
            try:
                with open(self.data_file, 'r', encoding='utf-8') as f:
                    data = json.load(f)
                    self.transactions = [Transaction.from_dict(t) for t in data.get('transactions', [])]
            except Exception as e:
                print(f"Erro ao carregar dados: {e}")
                self.transactions = []
        else:
            self.transactions = []

    def _save_data(self):
        """Salva dados no arquivo JSON."""
        try:
            data = {
                'transactions': [t.to_dict() for t in self.transactions],
                'updated_at': datetime.now().isoformat()
            }
            with open(self.data_file, 'w', encoding='utf-8') as f:
                json.dump(data, f, indent=2, ensure_ascii=False)
        except Exception as e:
            print(f"Erro ao salvar dados: {e}")

    def adicionar_transacao(
        self,
        descricao: str,
        valor: float,
        tipo: TransactionType,
        categoria: str,
        data: Optional[datetime] = None,
        observacoes: Optional[str] = None
    ) -> Transaction:
        """
        Adiciona uma nova transação.

        Args:
            descricao: Descrição da transação
            valor: Valor da transação
            tipo: Tipo (RECEITA ou DESPESA)
            categoria: Categoria da transação
            data: Data da transação (padrão: hoje)
            observacoes: Observações adicionais

        Returns:
            A transação criada
        """
        if data is None:
            data = datetime.now()

        transaction = Transaction(
            id=str(uuid.uuid4()),
            descricao=descricao,
            valor=abs(valor),  # Garante valor positivo
            tipo=tipo,
            categoria=categoria,
            data=data,
            observacoes=observacoes
        )

        self.transactions.append(transaction)
        self._save_data()
        return transaction

    def remover_transacao(self, transaction_id: str) -> bool:
        """
        Remove uma transação pelo ID.

        Args:
            transaction_id: ID da transação a remover

        Returns:
            True se removida com sucesso, False caso contrário
        """
        original_length = len(self.transactions)
        self.transactions = [t for t in self.transactions if t.id != transaction_id]

        if len(self.transactions) < original_length:
            self._save_data()
            return True
        return False

    def editar_transacao(
        self,
        transaction_id: str,
        descricao: Optional[str] = None,
        valor: Optional[float] = None,
        categoria: Optional[str] = None,
        data: Optional[datetime] = None,
        observacoes: Optional[str] = None
    ) -> Optional[Transaction]:
        """
        Edita uma transação existente.

        Args:
            transaction_id: ID da transação
            descricao: Nova descrição
            valor: Novo valor
            categoria: Nova categoria
            data: Nova data
            observacoes: Novas observações

        Returns:
            A transação editada ou None se não encontrada
        """
        for transaction in self.transactions:
            if transaction.id == transaction_id:
                if descricao is not None:
                    transaction.descricao = descricao
                if valor is not None:
                    transaction.valor = abs(valor)
                if categoria is not None:
                    transaction.categoria = categoria
                if data is not None:
                    transaction.data = data
                if observacoes is not None:
                    transaction.observacoes = observacoes

                self._save_data()
                return transaction
        return None

    def listar_transacoes(
        self,
        tipo: Optional[TransactionType] = None,
        categoria: Optional[str] = None,
        data_inicio: Optional[datetime] = None,
        data_fim: Optional[datetime] = None
    ) -> List[Transaction]:
        """
        Lista transações com filtros opcionais.

        Args:
            tipo: Filtrar por tipo (RECEITA ou DESPESA)
            categoria: Filtrar por categoria
            data_inicio: Data inicial
            data_fim: Data final

        Returns:
            Lista de transações filtradas
        """
        filtered = self.transactions.copy()

        if tipo is not None:
            filtered = [t for t in filtered if t.tipo == tipo]

        if categoria is not None:
            filtered = [t for t in filtered if t.categoria == categoria]

        if data_inicio is not None:
            filtered = [t for t in filtered if t.data >= data_inicio]

        if data_fim is not None:
            filtered = [t for t in filtered if t.data <= data_fim]

        # Ordena por data (mais recentes primeiro)
        filtered.sort(key=lambda t: t.data, reverse=True)

        return filtered

    def calcular_saldo(
        self,
        data_inicio: Optional[datetime] = None,
        data_fim: Optional[datetime] = None
    ) -> Dict[str, float]:
        """
        Calcula o saldo financeiro.

        Args:
            data_inicio: Data inicial para cálculo
            data_fim: Data final para cálculo

        Returns:
            Dicionário com receitas, despesas e saldo
        """
        transacoes = self.listar_transacoes(data_inicio=data_inicio, data_fim=data_fim)

        receitas = sum(t.valor for t in transacoes if t.tipo == TransactionType.RECEITA)
        despesas = sum(t.valor for t in transacoes if t.tipo == TransactionType.DESPESA)
        saldo = receitas - despesas

        return {
            'receitas': receitas,
            'despesas': despesas,
            'saldo': saldo
        }

    def relatorio_por_categoria(
        self,
        tipo: Optional[TransactionType] = None,
        data_inicio: Optional[datetime] = None,
        data_fim: Optional[datetime] = None
    ) -> Dict[str, float]:
        """
        Gera relatório de gastos/receitas por categoria.

        Args:
            tipo: Tipo de transação (RECEITA ou DESPESA)
            data_inicio: Data inicial
            data_fim: Data final

        Returns:
            Dicionário com categorias e valores totais
        """
        transacoes = self.listar_transacoes(
            tipo=tipo,
            data_inicio=data_inicio,
            data_fim=data_fim
        )

        relatorio = defaultdict(float)
        for t in transacoes:
            relatorio[t.categoria] += t.valor

        # Ordena por valor (maior para menor)
        return dict(sorted(relatorio.items(), key=lambda x: x[1], reverse=True))

    def buscar_transacao(self, transaction_id: str) -> Optional[Transaction]:
        """
        Busca uma transação pelo ID.

        Args:
            transaction_id: ID da transação

        Returns:
            A transação encontrada ou None
        """
        for transaction in self.transactions:
            if transaction.id == transaction_id:
                return transaction
        return None
