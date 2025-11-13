#!/usr/bin/env python3
"""
Exemplo de uso do sistema de finanças pessoais.
Este script demonstra como usar o sistema programaticamente.
"""
from datetime import datetime, timedelta
from src.finance_manager import FinanceManager
from src.transaction import TransactionType


def main():
    """Exemplo de uso do sistema."""
    print("=" * 60)
    print("  EXEMPLO DE USO - ORGANIZADOR DE FINANÇAS")
    print("=" * 60)

    # Criar gerenciador com arquivo de exemplo
    manager = FinanceManager(data_file="data/exemplo_financas.json")

    print("\n📝 Adicionando transações de exemplo...")

    # Adicionar algumas receitas
    manager.adicionar_transacao(
        descricao="Salário Novembro",
        valor=5000.00,
        tipo=TransactionType.RECEITA,
        categoria="Salário",
        data=datetime(2025, 11, 1)
    )

    manager.adicionar_transacao(
        descricao="Freelance - Site",
        valor=1500.00,
        tipo=TransactionType.RECEITA,
        categoria="Freelance",
        data=datetime(2025, 11, 10)
    )

    # Adicionar algumas despesas
    manager.adicionar_transacao(
        descricao="Supermercado",
        valor=450.50,
        tipo=TransactionType.DESPESA,
        categoria="Alimentação",
        data=datetime(2025, 11, 5)
    )

    manager.adicionar_transacao(
        descricao="Conta de Luz",
        valor=180.00,
        tipo=TransactionType.DESPESA,
        categoria="Moradia",
        data=datetime(2025, 11, 10)
    )

    manager.adicionar_transacao(
        descricao="Gasolina",
        valor=250.00,
        tipo=TransactionType.DESPESA,
        categoria="Transporte",
        data=datetime(2025, 11, 8)
    )

    manager.adicionar_transacao(
        descricao="Academia",
        valor=120.00,
        tipo=TransactionType.DESPESA,
        categoria="Saúde",
        data=datetime(2025, 11, 1)
    )

    manager.adicionar_transacao(
        descricao="Cinema",
        valor=80.00,
        tipo=TransactionType.DESPESA,
        categoria="Lazer",
        data=datetime(2025, 11, 12)
    )

    print("✅ Transações adicionadas!\n")

    # Listar todas as transações
    print("=" * 60)
    print("📋 TODAS AS TRANSAÇÕES")
    print("=" * 60)
    transacoes = manager.listar_transacoes()
    for t in transacoes:
        print(f"  {t}")

    # Calcular saldo
    print("\n" + "=" * 60)
    print("💰 SALDO FINANCEIRO")
    print("=" * 60)
    saldo = manager.calcular_saldo()
    print(f"  💰 Receitas:  R$ {saldo['receitas']:>10.2f}")
    print(f"  💸 Despesas:  R$ {saldo['despesas']:>10.2f}")
    print(f"  {'=' * 40}")
    print(f"  💵 Saldo:     R$ {saldo['saldo']:>10.2f}")

    # Relatório de despesas por categoria
    print("\n" + "=" * 60)
    print("📊 DESPESAS POR CATEGORIA")
    print("=" * 60)
    relatorio = manager.relatorio_por_categoria(tipo=TransactionType.DESPESA)
    total_despesas = sum(relatorio.values())

    for categoria, valor in relatorio.items():
        percentual = (valor / total_despesas * 100) if total_despesas > 0 else 0
        print(f"  {categoria:<20} R$ {valor:>8.2f}  ({percentual:>5.1f}%)")

    # Relatório de receitas por categoria
    print("\n" + "=" * 60)
    print("📈 RECEITAS POR CATEGORIA")
    print("=" * 60)
    relatorio = manager.relatorio_por_categoria(tipo=TransactionType.RECEITA)
    total_receitas = sum(relatorio.values())

    for categoria, valor in relatorio.items():
        percentual = (valor / total_receitas * 100) if total_receitas > 0 else 0
        print(f"  {categoria:<20} R$ {valor:>8.2f}  ({percentual:>5.1f}%)")

    print("\n" + "=" * 60)
    print("✅ Exemplo concluído! Dados salvos em: data/exemplo_financas.json")
    print("=" * 60)


if __name__ == "__main__":
    main()
