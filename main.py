#!/usr/bin/env python3
"""
Interface de linha de comando para o sistema de finanças pessoais.
"""
import sys
from datetime import datetime
from typing import Optional

from src.finance_manager import FinanceManager
from src.transaction import TransactionType
from src.categories import Categories


class FinanceCLI:
    """Interface de linha de comando para gerenciamento financeiro."""

    def __init__(self):
        """Inicializa a CLI."""
        self.manager = FinanceManager()
        self.running = True

    def limpar_tela(self):
        """Limpa a tela do terminal."""
        print("\n" * 2)

    def mostrar_menu_principal(self):
        """Exibe o menu principal."""
        print("=" * 60)
        print("  💰 ORGANIZADOR DE FINANÇAS PESSOAIS 💰")
        print("=" * 60)
        print("\n[1] Adicionar Transação")
        print("[2] Listar Transações")
        print("[3] Editar Transação")
        print("[4] Remover Transação")
        print("[5] Ver Saldo")
        print("[6] Relatório por Categoria")
        print("[7] Relatório Mensal")
        print("[0] Sair")
        print("=" * 60)

    def ler_opcao(self, prompt: str = "Escolha uma opção: ") -> str:
        """Lê uma opção do usuário."""
        return input(prompt).strip()

    def ler_valor(self, prompt: str) -> float:
        """Lê um valor monetário do usuário."""
        while True:
            try:
                valor_str = input(prompt).strip().replace(',', '.')
                valor = float(valor_str)
                if valor <= 0:
                    print("⚠️  Valor deve ser maior que zero!")
                    continue
                return valor
            except ValueError:
                print("⚠️  Valor inválido! Use números (ex: 100.50)")

    def ler_data(self, prompt: str) -> datetime:
        """Lê uma data do usuário."""
        while True:
            data_str = input(prompt).strip()
            if not data_str:
                return datetime.now()
            try:
                return datetime.strptime(data_str, "%d/%m/%Y")
            except ValueError:
                print("⚠️  Data inválida! Use o formato DD/MM/AAAA")

    def escolher_categoria(self, tipo: TransactionType) -> str:
        """Permite ao usuário escolher uma categoria."""
        if tipo == TransactionType.RECEITA:
            categorias = Categories.get_categorias_receita()
            print("\n📈 CATEGORIAS DE RECEITA:")
        else:
            categorias = Categories.get_categorias_despesa()
            print("\n📉 CATEGORIAS DE DESPESA:")

        for i, cat in enumerate(categorias, 1):
            print(f"[{i}] {cat}")

        while True:
            try:
                opcao = int(input("\nEscolha uma categoria (número): "))
                if 1 <= opcao <= len(categorias):
                    return categorias[opcao - 1]
                print("⚠️  Opção inválida!")
            except ValueError:
                print("⚠️  Digite um número válido!")

    def adicionar_transacao(self):
        """Adiciona uma nova transação."""
        print("\n" + "=" * 60)
        print("  ➕ ADICIONAR TRANSAÇÃO")
        print("=" * 60)

        print("\n[1] Receita")
        print("[2] Despesa")
        tipo_opcao = self.ler_opcao("\nTipo de transação: ")

        if tipo_opcao == "1":
            tipo = TransactionType.RECEITA
        elif tipo_opcao == "2":
            tipo = TransactionType.DESPESA
        else:
            print("⚠️  Opção inválida!")
            return

        descricao = input("\nDescrição: ").strip()
        if not descricao:
            print("⚠️  Descrição não pode ser vazia!")
            return

        valor = self.ler_valor("Valor (R$): ")
        categoria = self.escolher_categoria(tipo)
        data = self.ler_data("Data (DD/MM/AAAA) [Enter para hoje]: ")
        observacoes = input("Observações (opcional): ").strip() or None

        transacao = self.manager.adicionar_transacao(
            descricao=descricao,
            valor=valor,
            tipo=tipo,
            categoria=categoria,
            data=data,
            observacoes=observacoes
        )

        print(f"\n✅ Transação adicionada com sucesso!")
        print(f"   {transacao}")

    def listar_transacoes(self):
        """Lista todas as transações."""
        print("\n" + "=" * 60)
        print("  📋 LISTA DE TRANSAÇÕES")
        print("=" * 60)

        print("\n[1] Todas")
        print("[2] Apenas Receitas")
        print("[3] Apenas Despesas")
        opcao = self.ler_opcao("\nFiltrar por: ")

        tipo = None
        if opcao == "2":
            tipo = TransactionType.RECEITA
        elif opcao == "3":
            tipo = TransactionType.DESPESA

        transacoes = self.manager.listar_transacoes(tipo=tipo)

        if not transacoes:
            print("\n📭 Nenhuma transação encontrada.")
            return

        print(f"\n{'ID':<8} | {'Data':<10} | {'Tipo':<8} | {'Valor':>12} | {'Categoria':<15} | Descrição")
        print("-" * 100)

        for t in transacoes:
            tipo_str = "💰 REC" if t.tipo == TransactionType.RECEITA else "💸 DES"
            valor_str = f"R$ {t.valor:>9.2f}"
            print(f"{t.id[:8]:<8} | {t.data.strftime('%d/%m/%Y'):<10} | {tipo_str:<8} | {valor_str:>12} | {t.categoria:<15} | {t.descricao}")

        print(f"\n📊 Total de transações: {len(transacoes)}")

    def editar_transacao(self):
        """Edita uma transação existente."""
        print("\n" + "=" * 60)
        print("  ✏️  EDITAR TRANSAÇÃO")
        print("=" * 60)

        # Lista transações primeiro
        transacoes = self.manager.listar_transacoes()
        if not transacoes:
            print("\n📭 Nenhuma transação para editar.")
            return

        print("\nTransações recentes:")
        for i, t in enumerate(transacoes[:10], 1):
            print(f"[{i}] {t}")

        try:
            opcao = int(input("\nEscolha uma transação (número) ou 0 para cancelar: "))
            if opcao == 0:
                return
            if 1 <= opcao <= min(10, len(transacoes)):
                transacao = transacoes[opcao - 1]
            else:
                print("⚠️  Opção inválida!")
                return
        except ValueError:
            print("⚠️  Digite um número válido!")
            return

        print(f"\nEditando: {transacao}")
        print("\n(Deixe em branco para manter o valor atual)")

        descricao = input(f"\nNova descrição [{transacao.descricao}]: ").strip() or None

        valor_str = input(f"Novo valor [{transacao.valor:.2f}]: ").strip()
        valor = None
        if valor_str:
            try:
                valor = float(valor_str.replace(',', '.'))
            except ValueError:
                print("⚠️  Valor inválido, mantendo o atual")

        print("\nDeseja mudar a categoria?")
        if input("[s/N]: ").strip().lower() == 's':
            categoria = self.escolher_categoria(transacao.tipo)
        else:
            categoria = None

        self.manager.editar_transacao(
            transaction_id=transacao.id,
            descricao=descricao,
            valor=valor,
            categoria=categoria
        )

        print("\n✅ Transação editada com sucesso!")

    def remover_transacao(self):
        """Remove uma transação."""
        print("\n" + "=" * 60)
        print("  🗑️  REMOVER TRANSAÇÃO")
        print("=" * 60)

        transacoes = self.manager.listar_transacoes()
        if not transacoes:
            print("\n📭 Nenhuma transação para remover.")
            return

        print("\nTransações recentes:")
        for i, t in enumerate(transacoes[:10], 1):
            print(f"[{i}] {t}")

        try:
            opcao = int(input("\nEscolha uma transação (número) ou 0 para cancelar: "))
            if opcao == 0:
                return
            if 1 <= opcao <= min(10, len(transacoes)):
                transacao = transacoes[opcao - 1]
            else:
                print("⚠️  Opção inválida!")
                return
        except ValueError:
            print("⚠️  Digite um número válido!")
            return

        print(f"\n⚠️  Tem certeza que deseja remover?")
        print(f"   {transacao}")

        if input("\n[s/N]: ").strip().lower() == 's':
            if self.manager.remover_transacao(transacao.id):
                print("\n✅ Transação removida com sucesso!")
            else:
                print("\n❌ Erro ao remover transação.")

    def ver_saldo(self):
        """Exibe o saldo atual."""
        print("\n" + "=" * 60)
        print("  💵 SALDO FINANCEIRO")
        print("=" * 60)

        print("\n[1] Saldo Total")
        print("[2] Saldo do Mês Atual")
        print("[3] Período Personalizado")
        opcao = self.ler_opcao("\nEscolha uma opção: ")

        data_inicio = None
        data_fim = None

        if opcao == "2":
            agora = datetime.now()
            data_inicio = datetime(agora.year, agora.month, 1)
            data_fim = datetime.now()
        elif opcao == "3":
            data_inicio = self.ler_data("Data inicial (DD/MM/AAAA): ")
            data_fim = self.ler_data("Data final (DD/MM/AAAA): ")

        saldo = self.manager.calcular_saldo(data_inicio, data_fim)

        print("\n" + "=" * 60)
        print(f"💰 Receitas:  R$ {saldo['receitas']:>12.2f}")
        print(f"💸 Despesas:  R$ {saldo['despesas']:>12.2f}")
        print("-" * 60)

        saldo_final = saldo['saldo']
        simbolo = "✅" if saldo_final >= 0 else "⚠️"
        print(f"{simbolo} Saldo:     R$ {saldo_final:>12.2f}")
        print("=" * 60)

    def relatorio_por_categoria(self):
        """Exibe relatório por categoria."""
        print("\n" + "=" * 60)
        print("  📊 RELATÓRIO POR CATEGORIA")
        print("=" * 60)

        print("\n[1] Despesas")
        print("[2] Receitas")
        opcao = self.ler_opcao("\nEscolha uma opção: ")

        tipo = None
        if opcao == "1":
            tipo = TransactionType.DESPESA
            titulo = "DESPESAS"
        elif opcao == "2":
            tipo = TransactionType.RECEITA
            titulo = "RECEITAS"
        else:
            print("⚠️  Opção inválida!")
            return

        relatorio = self.manager.relatorio_por_categoria(tipo=tipo)

        if not relatorio:
            print(f"\n📭 Nenhuma {titulo.lower()} encontrada.")
            return

        total = sum(relatorio.values())

        print(f"\n{titulo} POR CATEGORIA:")
        print("=" * 60)
        print(f"{'Categoria':<20} | {'Valor':>15} | {'%':>8}")
        print("-" * 60)

        for categoria, valor in relatorio.items():
            percentual = (valor / total * 100) if total > 0 else 0
            print(f"{categoria:<20} | R$ {valor:>12.2f} | {percentual:>7.1f}%")

        print("-" * 60)
        print(f"{'TOTAL':<20} | R$ {total:>12.2f} | {100:>7.1f}%")
        print("=" * 60)

    def relatorio_mensal(self):
        """Exibe relatório do mês atual."""
        print("\n" + "=" * 60)
        print("  📅 RELATÓRIO MENSAL")
        print("=" * 60)

        agora = datetime.now()
        data_inicio = datetime(agora.year, agora.month, 1)
        data_fim = datetime.now()

        print(f"\nPeríodo: {data_inicio.strftime('%d/%m/%Y')} a {data_fim.strftime('%d/%m/%Y')}")

        # Saldo
        saldo = self.manager.calcular_saldo(data_inicio, data_fim)
        print("\n📊 RESUMO:")
        print(f"  💰 Receitas:  R$ {saldo['receitas']:.2f}")
        print(f"  💸 Despesas:  R$ {saldo['despesas']:.2f}")
        print(f"  💵 Saldo:     R$ {saldo['saldo']:.2f}")

        # Despesas por categoria
        print("\n💸 DESPESAS POR CATEGORIA:")
        relatorio_despesas = self.manager.relatorio_por_categoria(
            tipo=TransactionType.DESPESA,
            data_inicio=data_inicio,
            data_fim=data_fim
        )

        if relatorio_despesas:
            for categoria, valor in list(relatorio_despesas.items())[:5]:
                print(f"  {categoria:<20} R$ {valor:>10.2f}")
        else:
            print("  Nenhuma despesa registrada")

        # Receitas por categoria
        print("\n💰 RECEITAS POR CATEGORIA:")
        relatorio_receitas = self.manager.relatorio_por_categoria(
            tipo=TransactionType.RECEITA,
            data_inicio=data_inicio,
            data_fim=data_fim
        )

        if relatorio_receitas:
            for categoria, valor in list(relatorio_receitas.items())[:5]:
                print(f"  {categoria:<20} R$ {valor:>10.2f}")
        else:
            print("  Nenhuma receita registrada")

        print("\n" + "=" * 60)

    def executar(self):
        """Executa o loop principal da CLI."""
        print("\n🎉 Bem-vindo ao Organizador de Finanças Pessoais!\n")

        while self.running:
            self.mostrar_menu_principal()
            opcao = self.ler_opcao()

            if opcao == "1":
                self.adicionar_transacao()
            elif opcao == "2":
                self.listar_transacoes()
            elif opcao == "3":
                self.editar_transacao()
            elif opcao == "4":
                self.remover_transacao()
            elif opcao == "5":
                self.ver_saldo()
            elif opcao == "6":
                self.relatorio_por_categoria()
            elif opcao == "7":
                self.relatorio_mensal()
            elif opcao == "0":
                print("\n👋 Até logo! Suas finanças foram salvas.")
                self.running = False
            else:
                print("\n⚠️  Opção inválida! Tente novamente.")

            if self.running:
                input("\nPressione Enter para continuar...")
                self.limpar_tela()


def main():
    """Função principal."""
    try:
        cli = FinanceCLI()
        cli.executar()
    except KeyboardInterrupt:
        print("\n\n👋 Programa interrompido. Até logo!")
        sys.exit(0)
    except Exception as e:
        print(f"\n❌ Erro inesperado: {e}")
        sys.exit(1)


if __name__ == "__main__":
    main()
