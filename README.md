# 💰 Organizador de Finanças Pessoais

Um sistema completo e intuitivo para gerenciar suas finanças pessoais através da linha de comando.

## 📋 Funcionalidades

- ✅ **Adicionar Transações**: Registre receitas e despesas com facilidade
- 📊 **Categorização**: Organize suas transações em categorias predefinidas
- 📝 **Edição e Exclusão**: Gerencie suas transações existentes
- 💵 **Cálculo de Saldo**: Visualize seu saldo total ou por período
- 📈 **Relatórios**: Gere relatórios detalhados por categoria e período
- 📅 **Relatório Mensal**: Acompanhe suas finanças mês a mês
- 💾 **Persistência**: Todos os dados são salvos automaticamente em JSON

## 🚀 Como Usar

### Instalação

1. Clone o repositório:
```bash
git clone <url-do-repositorio>
cd finan-as
```

2. Execute o programa:
```bash
python main.py
```

Não há dependências externas! O sistema usa apenas bibliotecas padrão do Python.

### Menu Principal

Ao executar o programa, você verá o seguinte menu:

```
============================================================
  💰 ORGANIZADOR DE FINANÇAS PESSOAIS 💰
============================================================

[1] Adicionar Transação
[2] Listar Transações
[3] Editar Transação
[4] Remover Transação
[5] Ver Saldo
[6] Relatório por Categoria
[7] Relatório Mensal
[0] Sair
============================================================
```

## 📖 Guia de Uso

### Adicionar uma Transação

1. Escolha a opção `[1]` no menu principal
2. Selecione o tipo: Receita ou Despesa
3. Digite a descrição (ex: "Salário", "Conta de luz")
4. Informe o valor em reais
5. Escolha a categoria apropriada
6. Digite a data ou pressione Enter para usar a data atual
7. Adicione observações (opcional)

### Categorias Disponíveis

**Receitas:**
- Salário
- Freelance
- Investimentos
- Presente
- Vendas
- Outras Receitas

**Despesas:**
- Alimentação
- Transporte
- Moradia
- Saúde
- Educação
- Lazer
- Vestuário
- Serviços
- Impostos
- Investimentos
- Outras Despesas

### Ver Saldo

Você pode visualizar seu saldo de três formas:
1. **Saldo Total**: Todas as transações desde o início
2. **Saldo do Mês Atual**: Apenas transações do mês corrente
3. **Período Personalizado**: Escolha as datas de início e fim

### Relatórios

O sistema oferece dois tipos de relatórios:

1. **Relatório por Categoria**: Mostra quanto você gastou ou recebeu em cada categoria, com percentuais
2. **Relatório Mensal**: Resumo completo do mês atual com:
   - Saldo total (receitas - despesas)
   - Top 5 categorias de despesas
   - Top 5 categorias de receitas

## 📁 Estrutura do Projeto

```
finan-as/
├── src/
│   ├── __init__.py           # Inicialização do pacote
│   ├── transaction.py        # Modelo de transação
│   ├── categories.py         # Gerenciador de categorias
│   └── finance_manager.py    # Gerenciador principal de finanças
├── data/
│   └── financas.json         # Arquivo de dados (criado automaticamente)
├── tests/                    # Testes (futuro)
├── main.py                   # Interface CLI
└── README.md                 # Este arquivo
```

## 💾 Armazenamento de Dados

Todas as transações são salvas automaticamente no arquivo `data/financas.json`. Este arquivo é criado automaticamente na primeira execução do programa.

**Formato do arquivo:**
```json
{
  "transactions": [
    {
      "id": "uuid-da-transacao",
      "descricao": "Salário",
      "valor": 5000.0,
      "tipo": "receita",
      "categoria": "Salário",
      "data": "2025-11-13T10:30:00",
      "observacoes": null
    }
  ],
  "updated_at": "2025-11-13T10:30:00"
}
```

## 🔧 Requisitos Técnicos

- Python 3.7 ou superior
- Nenhuma dependência externa

## 📝 Exemplos de Uso

### Exemplo 1: Registrar Salário

```
1. Escolha [1] Adicionar Transação
2. Escolha [1] Receita
3. Descrição: Salário Novembro
4. Valor: 5000
5. Categoria: [1] Salário
6. Data: (Enter para hoje)
7. Observações: (Enter para pular)
```

### Exemplo 2: Registrar Despesa

```
1. Escolha [1] Adicionar Transação
2. Escolha [2] Despesa
3. Descrição: Mercado
4. Valor: 450.50
5. Categoria: [1] Alimentação
6. Data: 10/11/2025
7. Observações: Compras do mês
```

### Exemplo 3: Ver Relatório Mensal

```
1. Escolha [7] Relatório Mensal
2. Veja o resumo completo do mês:
   - Total de receitas
   - Total de despesas
   - Saldo
   - Principais categorias
```

## 🎯 Próximas Funcionalidades (Planejadas)

- [ ] Exportação para CSV/Excel
- [ ] Gráficos e visualizações
- [ ] Metas de gastos por categoria
- [ ] Importação de extratos bancários
- [ ] Interface web
- [ ] Backup automático
- [ ] Múltiplas contas/carteiras

## 🤝 Contribuindo

Contribuições são bem-vindas! Sinta-se à vontade para:
- Reportar bugs
- Sugerir novas funcionalidades
- Enviar pull requests

## 📄 Licença

Este projeto é de código aberto e está disponível para uso pessoal e comercial.

## 🙋 Suporte

Se você encontrar algum problema ou tiver dúvidas:
1. Verifique este README
2. Abra uma issue no repositório
3. Entre em contato com o mantenedor

---

**Desenvolvido com ❤️ para ajudar você a organizar suas finanças!**
